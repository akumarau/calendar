#!/usr/bin/env python3
"""The one place that sets where trips are measured from.

To change the starting point, edit START_NAME and START, then set DRIVE = {}
or replace it with new figures. Use a public landmark, never a home address.
"""
import astro_engine as A

START_NAME = "North Sydney Station"
START = (-33.84116, 151.20740)

# Typical drive from START, without traffic: (minutes, road km), from OpenStreetMap roads via OSRM.
DRIVE = {
    "milkyway2027-20270206": (95, 110),
    "milkyway2027-20270305": (115, 129),
    "milkyway2027-20270306": (110, 121),
    "milkyway2027-20270402": (130, 159),
    "milkyway2027-20270410": (110, 123),
    "milkyway2027-20270501": (80, 85),
    "milkyway2027-20270508": (150, 149),
    "milkyway2027-20270605": (110, 123),
    "milkyway2027-20270626": (95, 110),
    "milkyway2027-20270703": (150, 149),
    "milkyway2027-20270731": (135, 157),
    "milkyway2027-20270828": (140, 142),
    "milkyway2027-20270925": (50, 40),
    "milkyway2027-20271030": (125, 124),
    "fullmoon2027-20261224": (10, 7),
    "fullmoon2027-20270122": (5, 5),
    "fullmoon2027-20270221": (135, 167),
    "fullmoon2027-20270322": (45, 40),
    "fullmoon2027-20270421": (110, 125),
    "fullmoon2027-20270520": (5, 1),
    "fullmoon2027-20270619": (5, 1),
    "fullmoon2027-20270718": (95, 110),
    "fullmoon2027-20270816": (5, 1),
    "fullmoon2027-20270916": (135, 167),
    "fullmoon2027-20271016": (165, 180),
    "fullmoon2027-20271114": (10, 8),
    "fullmoon2027-20271213": (115, 126),
}


def line(uid, cam):
    dist, _ = A.distance_bearing(*START, *cam)
    text = f"From {START_NAME}: about {max(1, round(dist / 1000))} km in a straight line"
    if uid in DRIVE:
        mins, km = DRIVE[uid]
        h, m = divmod(mins, 60)
        t = " ".join(x for x in (f"{h} h" if h else "", f"{m} min" if m else "") if x)
        text += f", roughly {t} by car without traffic ({km} km by road)"
    return text + "."
