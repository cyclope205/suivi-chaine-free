import re
import unicodedata
import xml.etree.ElementTree as ET
from datetime import UTC, datetime, timedelta

from homeassistant.helpers.aiohttp_client import async_get_clientsession

URL = "https://xmltvfr.fr/xmltv/xmltv_tnt.xml"
FULL_URL = "https://xmltvfr.fr/xmltv/xmltv_fr.xml"
BY_NAME = {
    "TF1": "TF1.fr",
    "France 2": "France2.fr",
    "France 3": "France3.fr",
    "Canal+": "CanalPlus.fr",
    "France 5": "France5.fr",
    "M6": "M6.fr",
    "Arte": "Arte.fr",
    "W9": "W9.fr",
    "TMC": "TMC.fr",
    "TFX": "NT1.fr",
    "LCP": "LaChaineParlementaire.fr",
    "France 4": "France4.fr",
    "BFM TV": "BFMTV.fr",
    "CNews": "CNews.fr",
    "CStar": "CStar.fr",
    "Gulli": "Gulli.fr",
    "T18": "T18.fr",
    "NOVO19": "NOVO19.fr",
    "TF1 Series Films": "TF1SeriesFilms.fr",
    "L'Equipe": "LEquipe21.fr",
    "6ter": "6ter.fr",
    "RMC Story": "Numero23.fr",
    "RMC Decouverte": "RMCDecouverte.fr",
    "RMC Life": "Cherie25.fr",
    "LCI": "LCI.fr",
    "franceinfo": "FranceInfo.fr",
    "Paris Premiere": "ParisPremiere.fr",
    "Canal+ Sport": "CanalPlusSport.fr",
    "Canal+ Cinema": "CanalPlusCinema.fr",
    "Planete+": "PlanetePlus.fr",
    "La Une": "LaUne.be",
    "Tipik": "LaDeux.be",
    "La Trois": "LaTrois.be",
    "Canal+ Series": "CanalPlusSeries.fr",
    "Canal+ Docs": "CanalPlusDocs.fr",
    "Canal+ Kids": "CanalPlusKIDS.fr",
    "Canal+ Grand Ecran": "CanalPlusGrandEcran.fr",
    "Canal+ Box Office": "CanalPlusBoxOffice.fr",
    "Canal+ Foot": "CanalPlusFoot.fr",
    "Canal+ Sport 360": "CanalPlusSport360.fr",
    "Canal+ Ligue 1": "CanalPlusLigue1.fr",
    "Canal+ Premier League": "CanalPlusPremierLeague.fr",
    "OCS": "CinePlusPremier.fr",
    "Cine+ Classic": "CinePlusClassic.fr",
    "Cine+ Festival": "CinePlusClub.fr",
    "Cine+ Emotion": "CinePlusEmotion.fr",
    "Cine+ Family": "CinePlusFamiz.fr",
    "Cine+ Frisson": "CinePlusFrisson.fr",
    "Eurosport 1": "Eurosport1.fr",
    "Eurosport 2": "Eurosport2.fr",
    "beIN Sports 1": "beINSPORTS1.fr",
    "beIN Sports 2": "beINSPORTS2.fr",
    "beIN Sports 3": "beINSPORTS3.fr",
    "RMC Sport 1": "RMCSport1.fr",
    "RMC Sport 2": "RMCSport2.fr",
    "RMC Sport 3": "RMCSport3.fr",
    "DAZN 1": "DAZN.fr",
    "Infosport+": "InfosportPlus.fr",
    "Golf+": "GolfPlus.fr",
    "Chasse et Peche": "ChasseEtPeche.fr",
    "Equidia": "Equidia.fr",
    "Cheval TV": "ChevalTV.fr",
    "Discovery Channel": "DiscoveryChannel.fr",
    "Discovery Investigation": "DiscoveryInvestigation.fr",
    "TLC": "DiscoveryScience.fr",
    "NatGeoWild": "NatGeoWild.fr",
    "National Geographic": "NationalGeographic.fr",
    "Histoire": "Histoire.fr",
    "Toute l'Histoire": "TouteHistoire.fr",
    "Ushuaia TV": "UshuaiaTV.fr",
    "Animaux": "Animaux.fr",
    "Seasons": "Seasons.fr",
    "Disney Channel": "DisneyChannel.fr",
    "Disney Junior": "DisneyJunior.fr",
    "Disney XD": "DisneyXD.fr",
    "Nickelodeon": "Nickelodeon.fr",
    "Nickelodeon Junior": "NickelodeonJunior.fr",
    "Nickelodeon Teen": "Nickelodeon4Teen.fr",
    "Cartoon Network": "CartoonNetwork.fr",
    "Boomerang": "Boomerang.fr",
    "Canal J": "CanalJ.fr",
    "Piwi+": "PIWI.fr",
    "TiJi": "TIJI.fr",
    "Mangas": "Mangas.fr",
    "TeleToon+": "TeleToonPlus.fr",
    "MTV": "MTV.fr",
    "MCM": "MCM.fr",
    "M6 Music": "M6Music.fr",
    "NRJ Hits": "NRJHits.fr",
    "Mezzo": "Mezzo.fr",
    "Comedie+": "ComediePlus.fr",
    "Comedy Central": "ComedyCentral.fr",
    "Crime District": "CrimeDistrict.fr",
    "WarnerTV": "WarnerTV.fr",
    "Syfy": "Syfy.fr",
    "Euronews": "Euronews.fr",
    "France 24": "France24.fr",
    "RTL9": "RTL9.fr",
    "TV Breizh": "TvBreizh.fr",
    "Polar+": "PolarPlus.fr",
    "Teva": "Teva.fr",
    "Serie Club": "serieclub.fr",
    "AB1": "AB1.fr",
}
IDS = {
    1: "TF1.fr",
    2: "France2.fr",
    3: "France3.fr",
    4: "France4.fr",
    5: "France5.fr",
    6: "M6.fr",
    7: "Arte.fr",
    8: "LaChaineParlementaire.fr",
    9: "W9.fr",
    10: "TMC.fr",
    11: "NT1.fr",
    12: "Gulli.fr",
    13: "BFMTV.fr",
    14: "CNews.fr",
    15: "LCI.fr",
    16: "FranceInfo.fr",
    17: "CStar.fr",
    18: "T18.fr",
    19: "NOVO19.fr",
    20: "TF1SeriesFilms.fr",
    21: "LEquipe21.fr",
    22: "6ter.fr",
    23: "Numero23.fr",
    24: "RMCDecouverte.fr",
    25: "Cherie25.fr",
}
_caches = {}


def _dt(value):
    if not value:
        return None
    value = value.strip()
    for fmt in ("%Y%m%d%H%M%S %z", "%Y%m%d%H%M%S"):
        try:
            parsed = datetime.strptime(value, fmt)
            return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)
        except ValueError:
            continue
    return None


def _norm(value):
    value = unicodedata.normalize("NFKD", value or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "", value)


def _parse(raw):
    root = ET.fromstring(raw)
    channels, programmes = {}, {}
    for elem in root.findall("channel"):
        icon = elem.find("icon")
        channels[elem.get("id")] = icon.get("src") if icon is not None else None
    for elem in root.findall("programme"):
        if elem.get("channel") in BY_NAME.values():
            title = elem.findtext("title")
            icon = elem.find("icon")
            programmes.setdefault(elem.get("channel"), []).append(
                (
                    _dt(elem.get("start")),
                    _dt(elem.get("stop")),
                    title,
                    icon.get("src") if icon is not None else None,
                )
            )
    return channels, programmes


async def _refresh(hass, url, cache):
    try:
        session = async_get_clientsession(hass)
        async with session.get(url, timeout=120) as resp:
            raw = await resp.read()
        channels, programmes = await hass.async_add_executor_job(_parse, raw)
        cache.update(at=datetime.now(UTC), channels=channels, programmes=programmes, retry_at=None)
    except Exception:
        cache["retry_at"] = datetime.now(UTC) + timedelta(minutes=5)
    finally:
        cache["task"] = None


async def current(hass, channel, name=None):
    cid = (
        IDS.get(channel)
        or BY_NAME.get(name)
        or next((v for k, v in BY_NAME.items() if _norm(k) == _norm(name)), None)
    )
    if not cid:
        return {}
    url = URL if cid in IDS.values() else FULL_URL
    cache = _caches.setdefault(
        url, {"at": None, "channels": {}, "programmes": {}, "retry_at": None, "task": None}
    )
    now = datetime.now(UTC)
    stale = not cache["at"] or now - cache["at"] > timedelta(hours=6)
    if stale and not cache["task"] and not (cache["retry_at"] and now < cache["retry_at"]):
        cache["task"] = hass.async_create_background_task(
            _refresh(hass, url, cache), "suivi_chaine_free_epg"
        )
    result = {"logo": cache["channels"].get(cid), "programme": None, "jaquette": None}
    for start, stop, title, icon in cache["programmes"].get(cid, []):
        if start and stop and start <= now < stop:
            result.update(programme=title, jaquette=icon)
            break
    return result
