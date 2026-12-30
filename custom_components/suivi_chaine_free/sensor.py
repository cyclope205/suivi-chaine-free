from datetime import timedelta

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import api, epg

SCAN_INTERVAL = timedelta(seconds=3)
SLUGS = {
    1: "tf1",
    2: "france_2",
    3: "france_3",
    4: "france_4",
    5: "france_5",
    6: "m6",
    7: "arte",
    8: "lcp",
    9: "w9",
    10: "tmc",
    11: "tfx",
    12: "gulli",
    13: "bfm_tv",
    14: "cnews",
    15: "lci",
    16: "franceinfo",
    17: "cstar",
    18: "t18",
    19: "novo19",
    20: "tf1_series_films",
    21: "l_equipe",
    22: "6ter",
    23: "rmc_story",
    24: "rmc_decouverte",
    25: "rmc_life",
}


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    try:
        found = await hass.async_add_executor_job(api.players, entry.data["app_token"])
    except Exception:
        found = [{"id": 1, "device_name": "Freebox Player"}]
    async_add_entities([ChaineFreePlayerSensor(entry.data["app_token"], p) for p in found], True)


class ChaineFreePlayerSensor(SensorEntity):
    _attr_name = "Suivi Chaine Free"
    _attr_icon = "mdi:television"

    def __init__(self, app_token, player=None):
        self._app_token = app_token
        player = player or {"id": 1}
        self._player_id = player.get("id", 1)
        self._attr_unique_id = (
            "chaine_free_player"
            if self._player_id == 1
            else f"chaine_free_player_{self._player_id}"
        )
        if self._player_id != 1:
            self._attr_name = (
                f"Chaine {player.get('device_name') or player.get('name') or 'Freebox Player'}"
            )
        self._attr_native_value = None
        self._attr_extra_state_attributes = {}
        self._attr_available = False

    async def async_update(self):
        try:
            data = await self.hass.async_add_executor_job(
                api.channel, self._app_token, self._player_id
            )
        except Exception:
            self._attr_available = False
            return
        attrs = {
            "channel": data["channel"],
            "app": data["app"],
            "logo": data.get("logo"),
            "programme": None,
            "jaquette": None,
        }
        slug = SLUGS.get(data["channel"])
        if slug:
            for state in self.hass.states.async_all("sensor"):
                if state.entity_id.endswith("_programme_tnt_fr_" + slug):
                    current = state.attributes.get("current") or {}
                    attrs["logo"] = attrs["logo"] or state.attributes.get("entity_picture")
                    attrs["programme"] = state.state
                    attrs["jaquette"] = current.get("icon") or current.get("poster")
                    break
        if True:
            fallback = await epg.current(self.hass, data["channel"], data["state"])
            attrs["logo"] = fallback.get("logo") or attrs["logo"]
            for key in ("programme", "jaquette"):
                attrs[key] = attrs[key] or fallback.get(key)
        self._attr_available = True
        self._attr_native_value = data["state"]
        self._attr_extra_state_attributes = attrs
        self._attr_entity_picture = attrs["logo"]
