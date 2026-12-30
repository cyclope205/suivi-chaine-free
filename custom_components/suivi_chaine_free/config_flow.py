import voluptuous as vol
from homeassistant import config_entries

from . import api
from .const import DOMAIN


class SuiviChaineFreeConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    def __init__(self):
        self._auth = None

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            if self._auth is None:
                try:
                    self._auth = await self.hass.async_add_executor_job(api.authorize)
                except Exception:
                    errors["base"] = "cannot_connect"
                else:
                    return await self.async_step_validate()
            else:
                return await self.async_step_validate()
        return self.async_show_form(step_id="user", data_schema=vol.Schema({}), errors=errors)

    async def async_step_validate(self, user_input=None):
        errors = {}
        if user_input is not None:
            try:
                result = await self.hass.async_add_executor_job(
                    api.authorize_status, self._auth["track_id"]
                )
            except Exception:
                errors["base"] = "cannot_connect"
            else:
                if result.get("status") == "granted":
                    await self.async_set_unique_id(DOMAIN)
                    self._abort_if_unique_id_configured()
                    return self.async_create_entry(
                        title="Suivi Chaine Free",
                        data={
                            "app_token": self._auth["app_token"],
                            "track_id": self._auth["track_id"],
                        },
                    )
                errors["base"] = "not_granted"
        return self.async_show_form(step_id="validate", data_schema=vol.Schema({}), errors=errors)
