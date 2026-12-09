"""The 72-Hour Zero-Capital $500 Playbook: fill barbershops' empty slots.

Writes one short playbook to /output/entry.txt (1-1000 chars, UTF-8).
Angle: barbershops / pangkas rambut with no online booking. Their pain is
empty chairs in quiet hours while Saturday walk-ins queue, plus no-shows.
The money mechanism is pay-per-filled-slot, not a flat page sale: the
deliverable is a 1-page booking site with a $5 no-show deposit link plus a
waitlist, and the shop pays $25 only for each empty slot the page fills
(first slot free). Four shops x 5 paid slots x $25 make $500 in 72 hours,
paid on completion. Standard library only; deterministic.
"""

import os

PLAYBOOK = (
    "72-HOUR $500 PLAYBOOK: BARBERSHOP EMPTY SLOTS AT $25 EACH\n"
    "H0-4 BUILD: your AI coding assistant builds a 1-page booking site "
    "(services, slots, $5 no-show deposit link) plus a waitlist, from a "
    "real barbershop's Instagram list. Host free on GitHub Pages. "
    "Cost: $0.\n"
    "H4-12 FIND: search Instagram '[city] barbershop', list 20 shops whose "
    "bio shows only a phone/WhatsApp number; note quiet hours from its "
    "posts.\n"
    "H12-48 DM each shop this exact message: 'Hi [name], [shop] has empty "
    "chairs [quiet hours] while Saturday walk-ins queue. I built a booking "
    "page with a $5 no-show deposit and waitlist that fills them: [link]. "
    "You pay $25 only per empty slot it fills, first slot free. Shall I "
    "switch it to your number?'\n"
    "H48-66 FILL: for each yes, swap in their number and services, put the "
    "link in their bio, log every filled slot. Bill $25 per paid slot, "
    "paid on completion by bank transfer.\n"
    "H66-72 MATH: 4 shops x (1 free + 5 paid) slots x $25 = $500. Ask each "
    "buyer for a barber friend's handle."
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
