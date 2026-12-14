#!/usr/bin/env python3
"""Writes one page per railway station from the open RailRuns station facts.

    python3 tools/build_station_pages.py [stations.json or its https address]

The facts come from the railruns-stations repository (ODbL; OpenStreetMap, RailTel's Wi-Fi list and
people's additions). By default the script reads ../railruns-stations/dist/stations.json, or pass the
published file: https://railruns.org/stations.json

It writes:
  stations/<code>.html      one page per station with enough facts to be useful (see MIN_FACTS)
  stations/<state>/index.html  one page per state, listing its stations by district
  _data/stations.json       the list the stations index page (stations/index.html) is drawn from
  _data/states.json         the states, for the same page

Run it again whenever the station facts change, then commit the result. A station that no longer
qualifies keeps its old page: the script lists those files at the end so a person can decide.
"""

from __future__ import annotations

import json
import math
import re
import subprocess
import sys
import urllib.request
from datetime import date
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = SITE.parent / "railruns-stations" / "dist" / "stations.json"

# A page needs at least this many facts (things at the station, places nearby, phone numbers).
# Below that it would be a name and a map, which helps nobody and makes search engines trust the
# rest of the site less.
MIN_FACTS = 3
NEAR_STATIONS = 5

# The same full names the app uses (RailRuns/Models/Models.swift, StationNames).
FULL_NAMES = {"TVC": "Thiruvananthapuram Central", "TVCN": "Thiruvananthapuram North", "VAK": "Varkala Sivagiri"}

FACILITIES = {
    "wifi": "Free Wi-Fi (RailWire)", "wheelchair": "Wheelchair access", "accessibleToilet": "Accessible toilet",
    "lift": "Lift", "escalator": "Escalator", "batteryCar": "Battery car", "waitingRoom": "Waiting room",
    "acWaitingRoom": "AC waiting room", "lounge": "Lounge", "retiringRoom": "Retiring rooms",
    "cloakRoom": "Cloak room", "toilets": "Toilets", "drinkingWater": "Drinking water", "food": "Food",
    "atm": "ATM", "pharmacy": "Pharmacy", "ticketCounter": "Ticket counter", "enquiry": "Enquiry counter",
    "parking": "Parking", "taxi": "Taxi stand",
}
NEARBY = {
    "food": "Food", "atm": "ATM", "pharmacy": "Pharmacy", "hospital": "Hospital", "police": "Police",
    "toilets": "Toilets", "drinkingWater": "Drinking water", "parking": "Parking", "taxi": "Taxi stand",
    "bus": "Bus stop", "hotel": "Hotel",
}
# The station facts give states, zones and languages as codes (railruns-stations scripts/from_osm.py).
STATES = {
    "AN": "Andaman and Nicobar Islands", "AP": "Andhra Pradesh", "AR": "Arunachal Pradesh", "AS": "Assam",
    "BR": "Bihar", "CG": "Chhattisgarh", "CH": "Chandigarh", "DH": "Dadra and Nagar Haveli and Daman and Diu",
    "DL": "Delhi", "GA": "Goa", "GJ": "Gujarat", "HP": "Himachal Pradesh", "HR": "Haryana", "JH": "Jharkhand",
    "JK": "Jammu and Kashmir", "KA": "Karnataka", "KL": "Kerala", "LA": "Ladakh", "LD": "Lakshadweep",
    "MH": "Maharashtra", "ML": "Meghalaya", "MN": "Manipur", "MP": "Madhya Pradesh", "MZ": "Mizoram",
    "NL": "Nagaland", "OD": "Odisha", "PB": "Punjab", "PY": "Puducherry", "RJ": "Rajasthan", "SK": "Sikkim",
    "TN": "Tamil Nadu", "TR": "Tripura", "TS": "Telangana", "UK": "Uttarakhand", "UP": "Uttar Pradesh",
    "WB": "West Bengal",
}
ZONES = {
    "CR": "Central Railway", "ER": "Eastern Railway", "ECR": "East Central Railway", "ECoR": "East Coast Railway",
    "NR": "Northern Railway", "NCR": "North Central Railway", "NER": "North Eastern Railway",
    "NFR": "Northeast Frontier Railway", "NWR": "North Western Railway", "SR": "Southern Railway",
    "SCR": "South Central Railway", "SER": "South Eastern Railway", "SECR": "South East Central Railway",
    "SWR": "South Western Railway", "WR": "Western Railway", "WCR": "West Central Railway",
    "KR": "Konkan Railway", "SCoR": "South Coast Railway",
}
LANGUAGES = {"ml": "Malayalam", "ta": "Tamil", "kn": "Kannada", "te": "Telugu", "mr": "Marathi", "gu": "Gujarati",
             "bn": "Bengali", "or": "Odia", "pa": "Punjabi", "as": "Assamese", "hi": "Hindi"}
OTHER_STATIONS = "Other stations"

CONTACTS = {
    "station": "Station", "stationMaster": "Station master",
    "rpf": "Railway Protection Force (RPF)", "grp": "Government Railway Police (GRP)",
}


def load(source: str) -> dict:
    if source.startswith("https://"):
        with urllib.request.urlopen(source, timeout=60) as response:
            return json.load(response)
    return json.loads(Path(source).read_text(encoding="utf-8"))


def full_name(name: str, code: str) -> str:
    if code in FULL_NAMES:
        return FULL_NAMES[code]
    text = name.strip()
    if text == text.upper() and any(c.isalpha() for c in text) and text != code:
        text = text.title()
    if len(text) >= 18 and text.endswith(" C"):
        text = text[:-2] + " Central"
    # Some mapped names already say "Railway Station" (once spelt "Raiway"); the pages add it themselves.
    text = re.sub(r"(?i)\s+(rail?way\s+)?station$", "", text)
    return text or code


def km_between(a: dict, b: dict) -> float:
    lat1, lon1, lat2, lon2 = map(math.radians, (a["latitude"], a["longitude"], b["latitude"], b["longitude"]))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def fact_count(station: dict) -> int:
    return sum(len(station.get(key) or []) for key in ("facilities", "nearby", "contacts"))


def walk(metres: int) -> str:
    return f"{metres} m"


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def joined(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def where_text(about: dict) -> str:
    """ "Thrissur district, Kerala", "Kerala", or "" when the state isn't known."""
    state = STATES.get(about.get("state", ""))
    if not state:
        return ""
    area = about.get("district") or about.get("place") or ""
    return f"{area}, {state}" if area and area.lower() != state.lower() else state


def about_text(name: str, code: str, about: dict) -> str:
    """A few plain sentences about the station, from the open facts; empty when too little is known."""
    sentences = []
    where = where_text(about)
    if where:
        sentences.append(f"{name} ({code}) is a railway station in {where}.")
    zone, division = ZONES.get(about.get("zone", "")), about.get("division")
    if zone and division:
        sentences.append(f"It is in {zone}'s {division} division.")
    elif zone:
        sentences.append(f"It is run by {zone}.")
    elif division:
        sentences.append(f"It is in the {division} railway division.")
    lines = about.get("lines") or []
    if lines:
        sentences.append(f"It is on the {' and the '.join(lines)}." if len(lines) <= 2
                         else f"Lines through it: {joined(lines)}.")
    if about.get("opened"):
        sentences.append(f"It opened in {about['opened']}.")
    return " ".join(sentences) if where else ""


def describe(name: str, code: str, facilities: list, nearby: list, contacts: list, where: str = "") -> str:
    """The search-result description: the station and where it is, then its most useful facts."""
    def plain(label: str) -> str:   # "Wheelchair access" -> "wheelchair access", but "ATM" stays
        return label if label[:2].isupper() else label[0].lower() + label[1:]

    bits = [plain(f["label"]) for f in facilities[:3]]
    bits += [f"{plain(n['label'])} {walk(n['metres'])} away" for n in nearby[:3]]
    if contacts:
        bits.append("station phone numbers")
    place = f" in {where}" if where else ""
    return f"{name} ({code}) railway station{place}: " + ", ".join(bits) + ". Helpline 139."


def last_changed(path: Path, front: str) -> str:
    """The day the page's content last changed, for the sitemap: kept while the content stays the same,
    so search engines can trust it. A page made before this date was kept takes its last commit's day."""
    if path.exists():
        old = path.read_text(encoding="utf-8")
        kept = re.search(r'^last_modified: "([0-9-]{10})"$', old, re.M)
        if re.sub(r'^last_modified: .*\n', "", old, flags=re.M) == f"---\n{front}\n---\n":
            if kept:
                return kept.group(1)
            committed = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)], cwd=SITE,
                                       capture_output=True, text=True).stdout.strip()
            if committed:
                return committed
    return date.today().isoformat()


def write_state_pages(out_dir: Path, by_state: dict[str, list[dict]]) -> list[dict]:
    """One page per state: its stations grouped by district, with the zones and divisions they belong to."""
    states = []
    for state, stations in sorted(by_state.items()):
        stations.sort(key=lambda s: (s["name"].lower(), s["code"]))
        groups: dict[str, list[dict]] = {}
        for s in stations:
            groups.setdefault(s["district"], []).append({"code": s["code"], "name": s["name"], "url": s["url"]})
        districts = [{"name": d, "stations": groups[d]} for d in sorted(g for g in groups if g != OTHER_STATIONS)]
        if OTHER_STATIONS in groups:
            districts.append({"name": OTHER_STATIONS if districts else "Stations", "stations": groups[OTHER_STATIONS]})
        zones = sorted({s["zone"] for s in stations if s["zone"]})
        divisions = sorted({s["division"] for s in stations if s["division"]})
        count = len(stations)
        url = f"/stations/{slug(state)}/"
        examples = joined([s["name"] for s in stations][:3]) if count >= 3 else joined([s["name"] for s in stations])
        page = {
            "layout": "state",
            "title": f"Railway stations in {state}",
            "description": f"{count} railway station{'s' if count != 1 else ''} in {state}, including {examples}: "
                           "facilities, what's a short walk away, phone numbers and nearby stations.",
            "state_name": state,
            "permalink": url,
            "station_count": count,
            "zones": zones,
            "divisions": divisions,
            "districts": districts,
        }
        front = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in page.items())
        folder = out_dir / slug(state)
        folder.mkdir(exist_ok=True)
        path = folder / "index.html"
        changed = last_changed(path, front)
        path.write_text(f"---\n{front}\nlast_modified: {json.dumps(changed)}\n---\n", encoding="utf-8")
        states.append({"name": state, "url": url, "count": count})
    return states


def main() -> None:
    source = sys.argv[1] if len(sys.argv) > 1 else str(DEFAULT_SOURCE)
    data = load(source)
    raw = data["stations"]

    chosen = {}
    for code, station in raw.items():
        if not re.fullmatch(r"[A-Z]{1,5}", code) or not station.get("location"):
            continue
        if fact_count(station) < MIN_FACTS:
            continue
        chosen[code] = station

    out_dir = SITE / "stations"
    out_dir.mkdir(exist_ok=True)
    index = []
    by_state: dict[str, list[dict]] = {}
    written = set()
    for code, station in sorted(chosen.items()):
        name = full_name(station["name"], code)
        facilities = [
            {"label": FACILITIES.get(f["kind"], f["kind"]), "where": f.get("where")}
            for f in station.get("facilities") or [] if f["kind"] in FACILITIES
        ]
        nearby = sorted(
            ({"label": NEARBY[n["kind"]], "metres": int(n["distanceMeters"])}
             for n in station.get("nearby") or [] if n["kind"] in NEARBY),
            key=lambda n: n["metres"],
        )
        contacts = [
            {"label": CONTACTS.get(c["kind"], c["kind"]), "number": c["number"]}
            for c in station.get("contacts") or [] if c.get("number")
        ]
        here = station["location"]
        near = sorted(
            ((km_between(here, other["location"]), other_code) for other_code, other in chosen.items() if other_code != code),
        )[:NEAR_STATIONS]
        near_stations = [
            {"code": other_code, "name": full_name(chosen[other_code]["name"], other_code), "km": round(km, 1),
             "url": f"/stations/{other_code.lower()}.html"}
            for km, other_code in near
        ]
        about = station.get("about") or {}
        where = where_text(about)
        state = STATES.get(about.get("state", ""))
        local = about.get("localName") or {}
        next_stations = [
            {"code": other, "name": full_name(raw[other]["name"], other),
             "url": f"/stations/{other.lower()}.html" if other in chosen else None}
            for other in about.get("next") or [] if other in raw
        ]
        page = {
            "layout": "station",
            "title": f"{name} railway station ({code})" + (f", {state}" if state else ""),
            "description": describe(name, code, facilities, nearby, contacts, where),
            "code": code,
            "station_name": name,   # not "name": Jekyll uses page.name for the file name
            "latitude": round(here["latitude"], 6),
            "longitude": round(here["longitude"], 6),
            "facilities": facilities,
            "nearby": nearby,
            "contacts": contacts,
            "near_stations": near_stations,
            "checked": station.get("checkedOn") or data.get("builtOn"),
        }
        if where:
            page["about"] = about_text(name, code, about)
            page["state_name"] = state
            page["state_url"] = f"/stations/{slug(state)}/"
        if local.get("name") and local.get("language") in LANGUAGES:
            page["local_name"] = local["name"]
            page["local_language"] = local["language"]
            page["local_language_name"] = LANGUAGES[local["language"]]
        if next_stations:
            page["next_stations"] = next_stations
        if about.get("wikidata"):
            page["wikidata"] = about["wikidata"]
        # JSON is valid YAML, so each value is written as JSON: no quoting surprises.
        front = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in page.items())
        path = out_dir / f"{code.lower()}.html"
        changed = last_changed(path, front)
        path.write_text(f"---\n{front}\nlast_modified: {json.dumps(changed)}\n---\n", encoding="utf-8")
        written.add(path.name)
        index.append({"code": code, "name": name, "url": f"/stations/{code.lower()}.html",
                      "letter": name[0].upper() if name[0].isalpha() else "#"})
        if state:
            by_state.setdefault(state, []).append({
                "code": code, "name": name, "url": f"/stations/{code.lower()}.html",
                "district": about.get("district") or OTHER_STATIONS,
                "zone": ZONES.get(about.get("zone", "")), "division": about.get("division"),
            })

    index.sort(key=lambda s: (s["name"].lower(), s["code"]))
    (SITE / "_data").mkdir(exist_ok=True)
    (SITE / "_data" / "stations.json").write_text(json.dumps(index, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")

    states = write_state_pages(out_dir, by_state)
    (SITE / "_data" / "states.json").write_text(json.dumps(states, ensure_ascii=False, indent=0) + "\n",
                                                 encoding="utf-8")

    stale = sorted(p.name for p in out_dir.glob("*.html") if p.name != "index.html" and p.name not in written)
    print(f"{len(written)} station pages from {len(raw)} stations (at least {MIN_FACTS} facts each); "
          f"{len(states)} state pages.")
    if stale:
        print(f"{len(stale)} older pages no longer qualify and were left in place:", ", ".join(stale))


if __name__ == "__main__":
    main()
