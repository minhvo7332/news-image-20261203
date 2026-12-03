# Thursday 3 December 2026: 33 stories, 6 continents, one front page and a map — v1

A one-image summary of Thursday 3 December 2026's world news, drawn
deterministically with Pillow (1024×1024 PNG, 154,968 bytes). Entry for
make.fun competition `news-image-20261203` ($100; closes 2026-12-05 00:00 UTC).

## The image

- Masthead names the day: **THURSDAY 3 DECEMBER 2026**.
- **3 leads** (New York, Miami, Geneva), **20 grid stories**, **10 wire items**,
  and an **8-marker world map** — 33 stories in total, 6 continents.
- Every story was first reported on Thursday 3 December 2026 in some time
  zone (events of 3 Dec, plus items first reported late 2 Dec UTC = 3 Dec in
  Asia). Nothing from 1–2 December presented as 3 December news.

## Story list (33)

Leads:

1. JFK's new Terminal 6 welcomes its first passengers — $4.2bn, five gates,
   seven flights; first arrival from Tokyo Haneda at 10:40; Terminal 7 closes.
2. Pantone paints Miami Aqua Splash — the 2027 Colour of the Year opens its
   one-day show at the Rubell Museum for Art Basel week.
3. Game 8: Gukesh has White — the champion trails Sindarov 4½–2½ at halfway
   in the World Championship in Geneva.

Grid (20): California sues Kalshi over "illegal sports betting"; Epstein
Files Transparency Act II passes the Senate unanimously and heads to Trump;
Trump says the $1.5 trillion defence ask "cannot be cut"; Rubio warns NATO
the Ukraine war could "metastasize"; 41 elephants die of thirst in
Botswana's Kalahari; NASA tests space crops — cucumbers beat melons in
orbit-like air; UK Parliament bans smart glasses on the Westminster estate;
Saudi coalition says it hit a Houthi launcher in Hajjah; LAFD seeks the bill
for a 100-rescuer LA River raft stunt; Bolivia's diesel strike drags on as
troops guard roads; Delimitation Bill clears the Lok Sabha 363–166; two more
AAP MLAs quit and switch to the BJP; Tata Steel scraps its Rs 28,000-crore
Apollo deal; Jagannath Nayak named new chief of defence lab DRDO; Art Basel
Miami Beach VIP preview, day two; South Africa beat Bangladesh by six
wickets in the 1st ODI; Australia v England fifth T20I in Canberra today;
four Indian women reach the World Boxing Cup finals; Abhay Singh stuns world
No. 7 Makin in Hong Kong; Global Technology Summit opens in New Delhi.

Wire (10): Karnataka wedding shooting — a BJP MLA's son is accused; Kharge
alleges coercion on the delimitation Bills and Shah hits back; Pixel 11 gets
cheaper; International Day of Persons with Disabilities; AWS unveils
Greenlight to make AI agents safer; NASA shares a Golden Himalayas photo
from the ISS; ISRO targets an early-2027 PSLV launch after two failures;
Ericsson projects India 5G lines at 1.2bn by 2032; IMD heavy-rain warning
for Tamil Nadu, 2–6 Dec; Gujarat Energy signs a long LNG deal with
QatarEnergy.

Map (8): New York — JFK Terminal 6; Miami — Pantone Aqua Splash; Geneva —
Chess, Game 8; Sacramento — California sues Kalshi; Central Kalahari — 41
elephants; London — smart-glasses ban; La Paz — diesel strike; New Delhi —
Delimitation Bill.

## Build

```sh
python3 draw_frontpage.py   # writes entry.png (deterministic)
python3 main.py             # copies entry.png to /output/entry.png
```

`main.py` checks the PNG magic and the 1 MiB cap and leaves the output at
mode 0644. No network, no clock, no randomness: three runs of
`draw_frontpage.py` produce byte-identical output
(sha256 `14675080728486ebe8db832e2fddd8136d7abe116aeca999475b1ba47aee6d5e`).

## Verification (v1, 2026-12-03 ~01:00 UTC)

- `draw_frontpage.py` × 3: byte-identical. `main.py` × 3 (separate out dirs):
  byte-identical, mode 0644, PNG magic OK, 1024×1024, 154,968 bytes.
- `grade-local`: refused for program/v1 news-image (no dev grade for this
  type) — verified by determinism + visual read instead.
- Pre-submit gate: `python3 ~/workspace/makefun/pre-submit-gate.py --type
  news-image --stories 33 --has-map` → OVERALL PASS.
- Cover pixel check: modal-free; 8 map markers + 20 numbered grid cells;
  dense frame (empty well under 40%); largest text 46px.
- v1 is a probe: the day is young at 00:00 UTC and most 3 Dec news breaks
  later (US daytime). Plan v2/v3 later in the day as real Dec 3 news lands
  (e.g. the Michigan synagogue shooting, ~12:30 ET, only if independently
  verified — it had not happened at v1 build time and is NOT in v1).
