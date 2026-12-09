"""The 72-Hour Zero-Capital $500 Playbook: 1-click booking pages for barbershops.

Writes one short playbook to /output/entry.txt (1-1000 chars, UTF-8).
Angle: barbershops / pangkas rambut with no online booking. Their pain is
walk-in queues plus empty slots no-shows leave unfilled. The deliverable is
a 1-click booking page (services, time slots, WhatsApp deposit) built once
as a reusable template plus one live demo from a real shop's Instagram
service list. Four sales at $125 each make $500 in
72 hours, paid on completion. Standard library only; deterministic.
"""

import os

PLAYBOOK = (
    "72-HOUR $500 PLAYBOOK: 1-CLICK BOOKING PAGES FOR BARBERSHOPS\n"
    "H0-4 BUILD: your AI coding assistant builds a reusable 1-page booking site "
    "(services, time slots, WhatsApp deposit button) plus one live demo from "
    "a real barbershop's Instagram service list. Host it free on "
    "GitHub Pages. Cost: $0.\n"
    "H4-12 FIND: on Instagram search '[city] barbershop' and list 20 shops "
    "whose bio shows only a phone/WhatsApp number, no booking link.\n"
    "H12-48 DM each shop this exact message: 'Hi [name], [shop] takes "
    "bookings by phone only, so walk-ins queue while empty slots stay "
    "empty. I build 1-click booking pages for barbershops - yours would "
    "look like this live demo: [link]. $125, live today on your link, and "
    "you pay only after it works. Shall I switch it to your number?'\n"
    "H48-66 CLOSE 4: for each yes, swap in their number and services, "
    "deploy to their link, send a 10-min screen-recording walkthrough. "
    "Paid on completion by bank transfer.\n"
    "H66-72 MATH: 4 x $125 = $500. Ask each buyer for one barber friend's "
    "handle."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    text = PLAYBOOK
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "playbook must be %d-%d chars, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if text != text.strip() or not text.strip():
        raise SystemExit("playbook must be non-blank text")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
