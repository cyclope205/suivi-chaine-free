import hashlib
import hmac
import json
import re
import ssl
import time
import urllib.request

from .const import APP_ID, BASE, NAMES

CTX = ssl._create_unverified_context()
_channels_cache = {"at": 0, "map": {}}


def call(method, path, data=None, session=None):
    headers = {"Content-Type": "application/json"}
    if session:
        headers["X-Fbx-App-Auth"] = session
    req = urllib.request.Request(
        BASE + path,
        method=method,
        headers=headers,
        data=json.dumps(data).encode() if data is not None else None,
    )
    with urllib.request.urlopen(req, timeout=10, context=CTX) as r:
        return json.loads(r.read().decode())


def authorize():
    res = call(
        "POST",
        "/login/authorize/",
        {
            "app_id": APP_ID,
            "app_name": "Suivi Chaine Free",
            "app_version": "1.0",
            "device_name": "Home Assistant",
        },
    )
    return res["result"]


def authorize_status(track_id):
    return call("GET", f"/login/authorize/{track_id}")["result"]


def _session(app_token):
    challenge = call("GET", "/login/")["result"]["challenge"]
    password = hmac.new(app_token.encode(), challenge.encode(), hashlib.sha1).hexdigest()
    return call("POST", "/login/session/", {"app_id": APP_ID, "password": password})["result"][
        "session_token"
    ]


def players(app_token):
    session = _session(app_token)
    try:
        result = call("GET", "/player/", session=session).get("result") or []
    finally:
        try:
            call("POST", "/login/logout/", {}, session=session)
        except Exception:
            pass
    ready = [
        p
        for p in result
        if isinstance(p, dict) and p.get("id") is not None and p.get("api_available") is not False
    ]
    return ready or [{"id": 1, "device_name": "Freebox Player"}]


def channel(app_token, player_id=1):
    challenge = call("GET", "/login/")["result"]["challenge"]
    password = hmac.new(app_token.encode(), challenge.encode(), hashlib.sha1).hexdigest()
    session = call("POST", "/login/session/", {"app_id": APP_ID, "password": password})["result"][
        "session_token"
    ]
    try:
        status = {}
        for version in ("v16", "v8", "v7", "v6", "v5"):
            try:
                status = call("GET", f"/player/{player_id}/api/{version}/status/", session=session)[
                    "result"
                ]
                if isinstance(status, dict) and status:
                    break
            except Exception:
                continue
        app0 = status.get("foreground_app") or {}
        m0 = re.search(r"channel=(\d+)", app0.get("cur_url") or "")
        info = {}
        if m0:
            number = int(m0.group(1))
            if time.time() - _channels_cache["at"] > 3600 or not _channels_cache["map"]:
                try:
                    bouquets = call("GET", "/tv/bouquets/", session=session)["result"]
                    channels = call("GET", "/tv/channels/", session=session)["result"]
                    mapping = {}
                    for bouquet in bouquets:
                        if not bouquet.get("channel_count"):
                            continue
                        for item in call(
                            "GET", f"/tv/bouquets/{bouquet['id']}/channels/", session=session
                        )["result"]:
                            if item.get("sub_number", 0) == 0 and item.get("number") not in mapping:
                                meta = channels.get(item.get("uuid")) or {}
                                logo = meta.get("logo_url")
                                mapping[item.get("number")] = {
                                    "name": meta.get("name"),
                                    "logo": ("https://mafreebox.freebox.fr" + logo)
                                    if logo
                                    else None,
                                }
                    if mapping:
                        _channels_cache.update(at=time.time(), map=mapping)
                except Exception:
                    pass
            info = _channels_cache["map"].get(number) or {}
    finally:
        try:
            call("POST", "/login/logout/", {}, session=session)
        except Exception:
            pass
    app = status.get("foreground_app") or {}
    ctx_channel = (app.get("context") or {}).get("channel") or {}
    if ctx_channel.get("channelNumber") is not None:
        number = int(ctx_channel["channelNumber"])
        return {
            "state": ctx_channel.get("channelName")
            or info.get("name")
            or NAMES.get(number, f"Chaine {number}"),
            "channel": number,
            "app": app.get("package"),
            "logo": info.get("logo"),
        }
    match = re.search(r"channel=(\d+)", app.get("cur_url") or "")
    if not match:
        return {"state": "Hors TV", "channel": None, "app": app.get("package")}
    number = int(match.group(1))
    return {
        "state": info.get("name") or NAMES.get(number, f"Chaine {number}"),
        "channel": number,
        "app": app.get("package"),
        "logo": info.get("logo"),
    }
