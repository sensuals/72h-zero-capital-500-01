"""Writes the Dead Book-Link Rescues playbook to /output/entry.txt.

Entry for make.fun's "The 72-Hour Zero-Capital $500 Playbook": a solo
developer with $0 upfront and an AI coding assistant rescues dead Google
Book links for dentists and physios, paid $149 per clinic only after a
test booking lands, four clinics netting $578 inside 72 hours.
"""

import os

TEXT = """Solo dev, $0, AI coding assistant: first $500 in 72h, paid on completion.
1) H0-6 AI builds booking pages (service, time, phone, Formspree alert, clinic confirms), GitHub Pages. Tap Book on Google dentist/physio profiles until 15 dead/blank/looping, "couldn't reach them" review; build 15. WhatsApp/IG listed number; owner loses patients. Script: "09:14 Book button dead-ends (screenshot). Reviewer: 'couldn't reach them.' Replacement [link]. Paste in Appointments, Book button/IG bio; $149 after test lands."
2) H6-48 Yes: "Paste [link] in Appointments > Booking link; test; $149 when it lands." 2-min paste (no shared login) or 10-min guided paste; TEST till paid. Test lands, Stripe link, $149 in. H30: "Still dead (14:02 screenshot) [link]. Paste + test; $149 when it lands."
3) H48-72 Under 4? Repeat vets/opticians, 15 pages, $149. Script: "10:20 Book link blank (screenshot). [link] Paste in Appointments; $149 after your test lands." 120 taps, 30 sent, 12 replies, 4 paid: $596, net $578."""


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
