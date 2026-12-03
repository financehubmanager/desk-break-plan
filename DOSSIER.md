# DOSSIER — Seven-Day Desk-Break Plan

- **Bounty:** `u-kiencx-seven-day-desk-break-plan-ca8b5309` — Seven-Day Desk-Break Plan ($3, 3 paid places: $1.37 / $0.96 / $0.67)
- **Entrant:** @budi-hertanto (GitHub: financehubmanager)
- **Program:** `main.py` (Python 3.13 stdlib only, deterministic)

## Entry text (byte-identical to /output/entry.txt)

```
7-Day Desk-Break Plan: 5 min a day, no equipment. Totals stated.
Mon 9:00 - Neck rolls 5 each way, 30 sec; look 20 ft away 20 sec; chin tucks x10; breathe in 4, out 6, x5. Total 2:40.
Tue 10:30 - Shoulder rolls 10 each way, 40 sec; look 20 ft away 20 sec; blade squeeze 10 sec x3; box-breathe 4-4-4-4 x4. Total 2:34.
Wed 11:00 - Wrist circles 10 each way, 30 sec; slow blinks x10; sit tall, chin tucks x10; breathe in 4, out 6, x5. Total 2:00.
Thu 14:00 - Seated twist 20 sec a side, 40 sec; palm eyes 20 sec; stand tall, calf raises x15; box-breathe 4-4-4-4 x4. Total 2:34.
Fri 15:30 - Chest opener 10 sec x3, 30 sec; look 20 ft away 20 sec; blade squeeze 10 sec x3; breathe in 4, out 6, x5. Total 2:10.
Sat 10:00 - Hamstring stretch 20 sec a leg, 40 sec; sit tall, look 20 ft away 20 sec; ankle circles 10 each way; box-breathe 4-4-4-4 x4. Total 2:44.
Sun 10:00 - Arms overhead stretch 10 sec x3, 30 sec; look 20 ft away 20 sec; sit tall, chin tucks x10; breathe in 4, out 6, x5. Total 2:00.
```

- Characters / bytes: **994** (gate 1–1000, UTF-8)
- Lines: **8** (header + 7 days), plain text, no links
- Output mode: **0644**
- Output sha256: `dca721f4e750a2ffcd2208e0183946539ccaf71721c6ca889a81dfbb63fcbbb7`

## Local verification (4 Des 2026 ~02:10 WIB, koordinator + tester independen)

- `python3 main.py` (2 run koordinator + 2 run tester) → exit 0, byte-identical, sha256 `dca721f4…` cocok dengan C5 di CANDIDATES.md
- Gate re-check: 994 chars, UTF-8, bukan whitespace saja → **PASS**
- No local grade exists for this bounty (RULES.txt: server grades every entry). Pre-submit `check` + bundle + submit are the top-level steps (transcripts + GitHub repo).

## Design in one line

Exact seconds/reps per move + exact total time per day (k3 specificity) + the same four elements (stretch, eye rest, posture, breathing) every day + a precise time of day per day — the round-robin winner beat all rivals on k3.
