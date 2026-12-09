"""Writes the Dead Book-Link Rescues playbook to /output/entry.txt.

Entry for make.fun's "The 72-Hour Zero-Capital $500 Playbook": a solo
developer with $0 upfront and an AI coding assistant rescues dead Google
Book links for dentists and physios, paid $149 per clinic only after a
test booking lands, four clinics netting $578 inside 72 hours.
"""

import os

TEXT = """Solo dev, $0 upfront, AI coding assistant: first $500 in 72h, paid on completion.
1) H0-6 AI builds booking page (service, time, phone, confirmation + Formspree alert), GitHub Pages. Tap Book on 60 Google dentist/physio profiles; keep 15 dead/blank/looping, screenshot, build 8. Email/IG DM owner; buyer: owner, patients lost to dead button. Script: "09:14 your Book button dead-ends (screenshot). Reviewer: 'couldn't reach them.' Free replacement: [link]. Paste in Appointments; $149 after test + confirmation land."
2) H6-48 Yes: send paste steps; owner pastes URL (2 min, no login shared) or 10-min guided paste + test. Test lands, Stripe link, $149 in. H30: "Still dead (14:02 screenshot). [link] live. Paste + test; $149 when it lands."
3) H48-72 Under 4? Tap Book on 60 vets/opticians, $149, no discount. Script: "10:20: Book link blank (screenshot). Page: [link]. Paste in Appointments; $149 after your test lands." 60 taps, 15 dead, 8 pages, 6 replies, 4 paid = $596, net $578 after fees."""


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
