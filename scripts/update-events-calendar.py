#!/usr/bin/env python3
"""Mirror the CPDSE events calendar into assets/data/events-calendar.ics.

The source calendar holds invitations, so its entries carry attendee lists,
organisers, email signatures, phone numbers and meeting links. None of that
may be published. This script downloads the calendar and writes a cleaned
copy:

- ATTENDEE and ORGANIZER properties are dropped.
- In DESCRIPTION, everything from the online-meeting block onwards is cut,
  and email addresses and phone numbers are removed.
- The run fails if an email address is still present afterwards (UID values,
  which are generated identifiers, are not counted).

Usage:
    python3 scripts/update-events-calendar.py            # download and clean
    python3 scripts/update-events-calendar.py FILE.ics   # clean a local file (for testing)

Standard library only.
"""

import re
import sys
import urllib.request
from pathlib import Path

CALENDAR_URL = "https://calendar.proton.me/api/calendar/v1/url/UpzCDxijJRWVQEDhaTiwMK81XtRUgwWRbcO_61QH_EZfTDW0Czg9lAzUKPVCpUitrXqtW5jo1B8RjivsvSpFxw==/calendar.ics?CacheKey=21o3DCCs8xsxJIWKZFilPg%3D%3D&PassphraseKey=hCzoAx4RH4SFgEZD0jk9mWPlYvKHGXWdBcIg9M_oX44%3D"
OUT = Path(__file__).resolve().parent.parent / "assets" / "data" / "events-calendar.ics"

DROP = re.compile(r"^(ATTENDEE|ORGANIZER)[;:]")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
MAILTO = re.compile(r"<mailto:[^>]*>")
PHONE = re.compile(r"(?:Phone|Mobile|Mob\.?|Tel\.?|Lync/Skype)\s*:?\s*\+?\d[\d ]{6,}", re.I)
MEETING = re.compile(r"(_{8,}|Microsoft Teams|Join the meeting|Join on your computer|Meeting ID)", re.I)


def unfold(text):
    """Physical lines -> logical properties (RFC 5545 line folding)."""
    props = []
    for line in text.replace("\r\n", "\n").split("\n"):
        if line[:1] in (" ", "\t") and props:
            props[-1] += line[1:]
        else:
            props.append(line)
    return props


def clean_description(prop):
    name, _, value = prop.partition(":")
    m = MEETING.search(value)
    if m:
        value = value[:m.start()]
    value = re.sub(r"\[cid:[^\]]*\]", "", value)
    value = MAILTO.sub("", value)
    value = EMAIL.sub("", value)
    value = PHONE.sub("", value)
    value = re.sub(r"(\\n|\s)+$", "", value)
    return f"{name}:{value}"


def fold(prop):
    """Fold a property to 75 octets per line, never splitting a character."""
    out, line, size = [], "", 0
    for ch in prop:
        n = len(ch.encode("utf-8"))
        if size + n > 75:
            out.append(line)
            line, size = " ", 1
        line += ch
        size += n
    out.append(line)
    return out


def clean(text):
    lines = []
    for prop in unfold(text):
        if DROP.match(prop):
            continue
        if prop.startswith("DESCRIPTION"):
            prop = clean_description(prop)
        lines.extend(fold(prop))
    cleaned = "\r\n".join(lines).rstrip("\r\n") + "\r\n"
    # UID values look like addresses (id@host) but are generated identifiers.
    checked = "\n".join(p for p in unfold(cleaned) if not p.startswith("UID:"))
    if EMAIL.search(checked) or "mailto:" in checked:
        raise SystemExit("Calendar still contains an email address after cleaning. Nothing written.")
    return cleaned


def main():
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        with urllib.request.urlopen(CALENDAR_URL, timeout=60) as r:
            raw = r.read().decode("utf-8")
    if len(raw) < 512 or "BEGIN:VCALENDAR" not in raw:
        raise SystemExit("Calendar download is unexpectedly small or not a calendar.")
    cleaned = clean(raw)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(cleaned)
    print(f"Updated calendar mirror: {OUT} ({len(cleaned.encode('utf-8'))} bytes, "
          f"{cleaned.count('BEGIN:VEVENT')} events)")


if __name__ == "__main__":
    main()
