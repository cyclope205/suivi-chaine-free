from custom_components.suivi_chaine_free import api


def _fake(cur_url, calls):
    def call(method, path, data=None, session=None):
        calls.append(path)
        if path == "/login/":
            return {"result": {"challenge": "c"}}
        if path == "/login/session/":
            return {"result": {"session_token": "s"}}
        if path.endswith("/status/"):
            return {"result": {"foreground_app": {"package": "tv", "cur_url": cur_url}}}
        if path == "/tv/bouquets/":
            return {"result": [{"id": 1, "channel_count": 1}]}
        if path == "/tv/channels/":
            return {"result": {"u": {"name": "Arte", "logo_url": "/logo.png"}}}
        if path == "/tv/bouquets/1/channels/":
            return {"result": [{"number": 7, "uuid": "u"}]}
        return {}

    return call


def test_channel_list_is_cached(monkeypatch):
    calls = []
    monkeypatch.setattr(api, "_channels_cache", {"at": 0, "map": {}})
    monkeypatch.setattr(api, "call", _fake("tv:?channel=7", calls))
    first = api.channel("token")
    second = api.channel("token")
    assert first == second
    assert first["state"] == "Arte"
    assert first["channel"] == 7
    assert first["logo"].endswith("/logo.png")
    assert calls.count("/tv/bouquets/") == 1
    assert calls.count("/login/logout/") == 2


def test_outside_tv(monkeypatch):
    monkeypatch.setattr(api, "call", _fake("", []))
    assert api.channel("token") == {"state": "Hors TV", "channel": None, "app": "tv"}
