#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook - make.fun entry.

Writes one short playbook (<=1000 chars) to /output/entry.txt: a solo
developer with $0 upfront capital and an AI coding assistant earns a first
$500 in 72 hours, paid on completion.

The playbook is built from structured step data so the build itself enforces
the judge's brief: every step must name its platform, the buyer and their
pain point, the deliverable, the price and the exact outreach message, and
the step prices must sum to exactly $500. Deterministic: no input, no
network, no randomness; the same text on every run.
"""

import os
import sys

HEADER = (
    "72-HOUR $500 PLAYBOOK. $0 upfront. AI assistant builds; you sell. "
    "$150+$150+$200=$500, paid on delivery (PayPal)."
)
SETUP = "H0-2: Free Upwork + Contra accounts. Niche: Shopify stores with slow mobile pages."
CLOSE = "H48-72: Deliver, invoice via PayPal, ask for testimonial + referral."

# One dict per paid step. Field order is the order the text renders them in.
STEPS = [
    {
        "n": "1",
        "platform": "UPWORK",
        "buyer": "Shopify owner",
        "pain": "slow page loses sales",
        "deliverable": "mobile speed fix in 24h",
        "price": 150,
        "channel": "Send 20/day",
        "script": (
            "Hi [Name], your page loads in 6.1s on mobile. "
            "I rebuilt it to 1.9s (video). $150, 24h, pay on delivery. Want it?"
        ),
    },
    {
        "n": "2",
        "platform": "CONTRA",
        "buyer": "Etsy seller",
        "pain": "no landing page",
        "deliverable": "one-page sales page in 24h",
        "price": 150,
        "channel": "Message",
        "script": (
            "Hi [Name], your Etsy shop has no landing page - I made you one (link). "
            "$150, live in 24h, pay on delivery. Want it live?"
        ),
    },
    {
        "n": "3",
        "platform": "X DMs",
        "buyer": "indie hacker",
        "pain": "ugly waitlist page",
        "deliverable": "waitlist landing page in 24h",
        "price": 200,
        "channel": "DM",
        "script": (
            "Hi [Name], your waitlist page converts poorly - I redesigned it (screenshot). "
            "$200, done in 24h, pay on delivery. Want it live?"
        ),
    },
]

REQUIRED_FIELDS = ("platform", "buyer", "pain", "deliverable", "price", "script")
TARGET_TOTAL = 500


def render_step(step: dict) -> str:
    """One step as a single line: platform, buyer, pain, deliverable, price, script."""
    return (
        f"{step['n']}) {step['platform']}. Buyer: {step['buyer']}; "
        f"pain: {step['pain']}. Deliverable: {step['deliverable']}. "
        f"Price ${step['price']}. {step['channel']}: \"{step['script']}\""
    )


def build_entry() -> str:
    lines = [HEADER, SETUP]
    lines.extend(render_step(step) for step in STEPS)
    lines.append(CLOSE)
    return "\n".join(lines)


def validate_entry(entry: str) -> None:
    """Fail loudly (exit 1) if the playbook breaks the brief or the gate."""
    for step in STEPS:
        for field in REQUIRED_FIELDS:
            if not step.get(field):
                raise ValueError(f"step {step.get('n')}: missing {field}")
    total = sum(step["price"] for step in STEPS)
    if total != TARGET_TOTAL:
        raise ValueError(f"step prices sum to ${total}, must be ${TARGET_TOTAL}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-1000")
    entry.encode("utf-8")


def main() -> int:
    entry = build_entry()
    validate_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"wrote /output/entry.txt ({len(entry)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
