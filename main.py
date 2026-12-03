#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun bounty
u-kiencx-seven-day-desk-break-plan-ca8b5309.

Writes one 7-day desk-break plan (994 chars) to /output/entry.txt.
Python 3.13 stdlib only; deterministic; no network, clock or random.
Reads only OUTPUT_DIR (harness output dir, default /output).
Entry: C5 "Angka penuh" — winner of the builder round-robin (DeepSeek,
4 wins, 1 split, 0 losses over C1/C3/C4/C5/C8/C9).
"""
import os
import stat

ENTRY = (
    "7-Day Desk-Break Plan: 5 min a day, no equipment. Totals stated.\n"
    "Mon 9:00 - Neck rolls 5 each way, 30 sec; look 20 ft away 20 sec; "
    "chin tucks x10; breathe in 4, out 6, x5. Total 2:40.\n"
    "Tue 10:30 - Shoulder rolls 10 each way, 40 sec; look 20 ft away "
    "20 sec; blade squeeze 10 sec x3; box-breathe 4-4-4-4 x4. Total 2:34.\n"
    "Wed 11:00 - Wrist circles 10 each way, 30 sec; slow blinks x10; "
    "sit tall, chin tucks x10; breathe in 4, out 6, x5. Total 2:00.\n"
    "Thu 14:00 - Seated twist 20 sec a side, 40 sec; palm eyes 20 sec; "
    "stand tall, calf raises x15; box-breathe 4-4-4-4 x4. Total 2:34.\n"
    "Fri 15:30 - Chest opener 10 sec x3, 30 sec; look 20 ft away 20 sec; "
    "blade squeeze 10 sec x3; breathe in 4, out 6, x5. Total 2:10.\n"
    "Sat 10:00 - Hamstring stretch 20 sec a leg, 40 sec; sit tall, look "
    "20 ft away 20 sec; ankle circles 10 each way; box-breathe 4-4-4-4 x4. "
    "Total 2:44.\n"
    "Sun 10:00 - Arms overhead stretch 10 sec x3, 30 sec; look 20 ft away "
    "20 sec; sit tall, chin tucks x10; breathe in 4, out 6, x5. Total 2:00.\n"
)


def validate_entry(text):
    """Gate from RULES.txt: UTF-8 text, 1-1000 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be str")
    if not (1 <= len(text) <= 1000):
        raise ValueError("entry length %d outside 1-1000" % len(text))
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    return text


def main():
    text = validate_entry(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
