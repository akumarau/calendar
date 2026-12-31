<p align="center">
  <img src="docs/banner.jpg" alt="Night scene of a Sydney style coast: the Milky Way and a full moon over the sea, an arch bridge, a lighthouse on a headland, and light trails on a race track. Title: Sydney calendar feeds." width="100%">
</p>

# Sydney calendar feeds

Three free calendars you can subscribe to in Outlook, Apple Calendar or Google Calendar.
They update by themselves once you subscribe.

**Feed page:** https://akumarau.github.io/calendar/

| Calendar | What is in it | Address to subscribe to |
|---|---|---|
| **Milky Way 2027** | 15 nights, February to October, with places, times and tides | `https://akumarau.github.io/calendar/milky-way-2027.ics` |
| **Full Moon 2027** | 13 evenings when the rising moon meets a landmark | `https://akumarau.github.io/calendar/full-moon-2027.ics` |
| **Sydney Motorsport Park** | Track days, races and driver training, refreshed daily | `https://akumarau.github.io/calendar/calendar.ics` |

## Subscribe

Copy an address from the table, then follow the steps for your calendar.

| App | Steps |
|---|---|
| **Outlook** (web) | **Calendar** > **Add calendar** > **Subscribe from web**. Paste the address, name it, then **Import**. |
| **iPhone or iPad** | In the Calendar app, **Calendars** > **Add Calendar** > **Add Subscription Calendar**. Paste the address. |
| **Mac** | In Calendar, **File** > **New Calendar Subscription**. Paste the address, then **Subscribe**. |
| **Google Calendar** (web) | Beside **Other calendars**, **+** > **From URL**. Paste the address, then **Add calendar**. |

Your calendar app decides how often it checks for changes. That can take from a few hours to more than a day.
Subscribed calendars are read only.

> [!IMPORTANT]
> This repository is public. Never put booking references, account numbers, home addresses, booked sessions or anyone's travel plans in a feed.

<details>
<summary><b>What is in this repository</b></summary>

| Path | Purpose |
|---|---|
| `docs/` | The feed page, the three `.ics` files and the images |
| `calendars/` | Python generators for the two astro calendars |
| `scraper.py` | Builds the motorsport calendar |
| `.github/workflows/update-calendar.yml` | Runs the scraper every day |

</details>

## Change an astro calendar

Each astro calendar has a Python generator in `calendars/` that writes its feed into `docs/`.

To change one:

1. Edit the events in the generator, for example `calendars/milky_way_2027.py`.
2. Run `python calendars/milky_way_2027.py`.
3. Commit the generator and the updated file in `docs/`.

Keep event UIDs stable so Outlook updates events instead of duplicating them.

To add a calendar, copy a generator, change the output file name and the events, then add it to the table above and to `docs/index.html`.

## Astro calendars 2027

Two photography planning feeds for Sydney and NSW. They list when and where the sky lines up, for anyone who wants to shoot it.
They are a guide to good dates, not a record of anyone's plans.

* **What:** the subject and the composition.
* **When:** shoot window, best moment, sunset, twilight and moon times in Sydney time.
* **Where:** a camera pin and a subject pin as Google Maps links, with distance and bearing.
* **Sky:** core or moon altitude and azimuth through the session.
* **Kit:** lens range, framing and starting settings for a full frame camera.
* **Starting point:** distance and typical drive from North Sydney Station. Change it in `calendars/start_point.py`.
* **Tides:** for coastal events, BOM 2027 high and low waters from the nearest standard port, the height at the key moment, and a caution when a rock platform is under water.
* **Field notes:** access, gates and safety.
* **Verify:** a prefilled TPE Web link (camera pin, subject pin and time) and PhotoPills steps.
* **Sources:** where every number came from.

Each event carries alerts 2 days before (weather check) and 3 hours before the start. Some apps ignore alerts in subscribed calendars, so set your own for a night you care about.

### Milky Way 2027

Weekend nights with a dark, moonless window, plus one deep sky evening. Coastal events list the tides, and those with a low tide limit keep to 90 minutes either side.

| Night | Site | Shot |
|---|---|---|
| Sat 6 Feb | Norah Head Lighthouse | Core rising beside the lighthouse |
| Thu 11 Feb | Blue Mountains | Deep sky workshop, evening targets and dark sky times |
| Fri 5 Mar | Little Blowhole, Kiama | Core over the rock platform at low tide |
| Sat 6 Mar | Cathedral Rocks, Kiama Downs | Core through the sea cave at low tide (01:03 to 03:38), then over the rock stacks |
| Fri 2 Apr | Bogey Hole, Newcastle | Core over the convict cut ocean pool at low tide |
| Sat 10 Apr | Bombo Headland Quarry | Core above the basalt columns |
| Sat 1 May | The Skillion, Terrigal | Core rising over the headland, no tide limit |
| Sat 8 May | Lake Lyell | Core rising above the water |
| Sat 5 Jun | Bombo Headland Quarry | Winter core rising over the basalt columns |
| Sat 26 Jun | Norah Head Lighthouse | Early evening core over the lighthouse at low tide |
| Sat 3 Jul | Lake Lyell | Winter core high above the water |
| Sat 31 Jul | Hampden Bridge, Kangaroo Valley | Core descending over the sandstone towers |
| Sat 28 Aug | Hassans Walls Lookout, Lithgow | Core setting over the Hartley Valley |
| Sat 25 Sep | Pittwater, Palm Beach | Core over Pittwater and Ku-ring-gai Chase |
| Sat 30 Oct | Mount Blackheath Lookout | Last core of the season over the Kanimbla Valley |

### Full Moon 2027

Starts with the 24 December 2026 supermoon. Each event is the evening where moonrise lands closest to sunset. The generator solves the exact camera pin where the rising moon sits on the landmark.

| Evening | Landmark | Camera spot | Alignment |
|---|---|---|---|
| Thu 24 Dec 2026 | Sydney Harbour Bridge (Christmas Eve supermoon) | Pirrama Park, Pyrmont | 21:02 |
| Fri 22 Jan | Sydney Harbour Bridge (supermoon) | Barangaroo Reserve | 20:44 |
| Sun 21 Feb | Nobbys Lighthouse | Stockton foreshore | 19:52 |
| Mon 22 Mar | Barrenjoey Lighthouse | West Head Lookout | 18:46 |
| Wed 21 Apr | Kiama Lighthouse | Black Beach, Kiama | 17:36 |
| Thu 20 May | Sydney Harbour Bridge | Blues Point Reserve | 17:28 |
| Sat 19 Jun | Sydney Harbour Bridge | Blues Point Reserve | 17:52 |
| Sun 18 Jul | Norah Head Lighthouse | Norah Head Rock Pool | 17:00 |
| Mon 16 Aug | Sydney Harbour Bridge | Blues Point Reserve | 17:24 |
| Thu 16 Sep | Nobbys Lighthouse | Stockton foreshore | 18:12 |
| Sat 16 Oct | Crookhaven Lighthouse | Orient Point | 20:06 |
| Sun 14 Nov | Anzac Bridge | Bicentennial Park, Glebe | 20:45 |
| Mon 13 Dec | Kiama Lighthouse | Kiama Surf Beach | 20:09 |

### Rebuild the astro feeds

```bash
pip install -r calendars/requirements-astro.txt
python calendars/milky_way_2027.py
python calendars/full_moon_2027.py
```

Tide data lives in `calendars/data/bom_tides_2027.json`, parsed from the BOM 2027 NSW tide table PDFs for Newcastle, Fort Denison and Port Kembla.
To refresh it, run `pip install pdfplumber` and then `python calendars/bom_tides.py`.

The first run downloads the JPL DE421 ephemeris (about 17 MB) into `calendars/`. It is git ignored.
Sites, subjects and field notes live in the `NIGHTS` and `PLAN` lists at the top of each generator.
All sky numbers are recomputed on every run.
Drive times in `calendars/start_point.py` are fixed figures from OpenStreetMap roads via OSRM, without traffic. Replace them if you change the starting point.

### Method and sources

* Moon phases match the US Naval Observatory 2027 table: https://aa.usno.navy.mil/calculated/moon/phases?year=2027
* Sun, moon and galactic core positions come from Skyfield with JPL DE421, with standard refraction (`calendars/astro_engine.py`).
* Site coordinates come from OpenStreetMap, © OpenStreetMap contributors. Ground heights and terrain horizons come from SRTM 30 m via OpenTopoData.
* Landmark heights are approximate. Check each shot in TPE Web or PhotoPills before you travel.
* TPE Web link format follows the TPE URL parameter guide: https://photoephemeris.com/en/help/general/tpe-url-parameters
* Tide predictions come from the Bureau of Meteorology 2027 NSW tide tables: [Newcastle](https://www.bom.gov.au/ntc/IDO59001/IDO59001_2027_NSW_TP004.pdf), [Port Kembla](https://www.bom.gov.au/ntc/IDO59001/IDO59001_2027_NSW_TP006.pdf) and [Sydney (Fort Denison)](https://www.bom.gov.au/ntc/IDO59001/IDO59001_2027_NSW_TP007.pdf).
  Times are local (AEST, or AEDT when in effect). Heights are metres above Lowest Astronomical Tide. Each site uses the nearest standard port, so treat times as approximate. Predictions exclude swell and wave run up.

Tide data attribution: Copyright Commonwealth of Australia 2026, Bureau of Meteorology. This product is based on Bureau of Meteorology information that has subsequently been modified. The Bureau does not necessarily support or endorse, or have any connection with, the product. In respect of that part of the information which is sourced from the Bureau, and to the maximum extent permitted by law: (i) the Bureau makes no representation and gives no warranty of any kind whether express, implied, statutory or otherwise in respect to the availability, accuracy, currency, completeness, quality or reliability of the information or that the information will be fit for any particular purpose or will not infringe any third party Intellectual Property rights; and (ii) the Bureau's liability for any loss, damage, cost or expense resulting from use of, or reliance on, the information is entirely excluded.

## Sydney Motorsport Park calendar

This feed is built from the public Sydney Motorsport Park (SMSP) event calendar. It is not an official feed, so check the venue before you travel:

https://events.sydneymotorsportpark.com.au/eventcalendar/s/

### How it works

1. GitHub Actions runs the scraper daily at 18:15 UTC, early morning in Sydney.
2. Playwright opens the dynamically rendered SMSP calendar.
3. The scraper extracts event data from structured data and rendered event links.
4. It writes:
   * `docs/calendar.ics`
   * `docs/events.json`
   * `docs/debug.json`

The workflow only commits those three files. It never touches the astro calendars.
If a run finds no events, or fewer than half of the last run, it stops and leaves the published calendar as it was.

### Run manually

Open **Actions** > **Update Sydney Motorsport Park calendar** > **Run workflow**.

### Diagnostics

If a run fails, open its log under **Actions**. `docs/debug.json` holds the details of the last good run.
It records a preview of the rendered page, candidate event links, and a limited sample of JSON responses captured while the page loads.

### Notes

* Timed SMSP events use `Australia/Sydney`.
* Stable event UIDs are generated from event URLs, so normal updates do not create duplicates.
* All day events use date values.

## GitHub Pages setup

**Settings** > **Pages**, under **Build and deployment**:

* **Source:** Deploy from a branch
* **Branch:** `main`
* **Folder:** `/docs`

## Licence

The code is under the [MIT licence](LICENSE). Tide data stays under the Bureau of Meteorology terms above, and event details belong to Sydney Motorsport Park.
