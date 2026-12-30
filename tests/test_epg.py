import asyncio

from custom_components.suivi_chaine_free import epg

XML = (
    b'<tv><channel id="TF1.fr"><icon src="logo"/></channel>'
    b'<programme channel="TF1.fr" start="20000101000000 +0000" stop="20990101000000 +0000">'
    b"<title>Journal</title></programme></tv>"
)


class _Response:
    def __init__(self, state):
        self.state = state

    async def __aenter__(self):
        self.state["calls"] += 1
        if self.state["fail"]:
            raise OSError
        return self

    async def __aexit__(self, *args):
        return False

    async def read(self):
        return XML


class _Session:
    def __init__(self, state):
        self.state = state

    def get(self, url, timeout):
        return _Response(self.state)


class _Hass:
    def async_create_background_task(self, coro, name):
        return asyncio.ensure_future(coro)

    async def async_add_executor_job(self, func, *args):
        return func(*args)


def test_guide_loads_in_background_and_waits_after_failure(monkeypatch):
    state = {"calls": 0, "fail": True}
    monkeypatch.setattr(epg, "_caches", {})
    monkeypatch.setattr(epg, "async_get_clientsession", lambda hass: _Session(state))

    async def scenario():
        hass = _Hass()
        assert (await epg.current(hass, 1))["programme"] is None
        await asyncio.sleep(0.01)
        await epg.current(hass, 1)
        await asyncio.sleep(0.01)
        assert state["calls"] == 1
        state["fail"] = False
        for cache in epg._caches.values():
            cache["retry_at"] = None
        await epg.current(hass, 1)
        await asyncio.sleep(0.01)
        result = await epg.current(hass, 1)
        assert result == {"logo": "logo", "programme": "Journal", "jaquette": None}
        assert state["calls"] == 2

    asyncio.run(scenario())
