"""Writes the 72-hour zero-capital $500 playbook to /output/entry.txt."""

import os

TEXT = """72 hours, $0 upfront, AI coding assistant: first $500, paid on completion.
Hour 0-2, Google Maps + Instagram: list 40 plumbers/HVAC shops rated 4.5+ with no booking page; they lose after-hours jobs to voicemail. With your AI assistant build one demo booking page (time, name, phone, SMS confirmation), re-skinnable per shop in 20 minutes.
Hour 2-10, Instagram DM: send each owner: "Hi, I built a booking page for [Shop] so customers book at midnight, not voicemail. Preview: [link]. $250 once, live today, no monthly fee. Want it on?" Next morning: "Still want the midnight bookings? Yours can be finished tonight."
Hour 10-48, delivery: per yes, re-skin the demo, connect their number, test one real booking by phone together, then collect $250 by Zelle/Venmo, then hand over the admin login. Two shops x $250 = $500.
Hour 48-72, buffer: if only one paid, DM 40 more shops using it as proof: "[Shop] took 3 bookings last night. Yours live by tomorrow, same $250." One more yes closes the $500."""


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
