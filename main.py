"""The First $1,000 Playbook — writes one short, realistic 7-day plan.

The plan is fixed text: no network, no randomness, no clock, no input
files. Running this program twice produces byte-identical output, so the
entry is fully deterministic.
"""

PLAN = (
    "Day 1: pick one niche — roofers in your city. Your AI agent lists 60 "
    "roofers with no online booking page, then drafts each a 3-line email "
    "offering a one-page booking site for $250, delivered in 24 hours. "
    "Day 2-3: send 20 emails a day; the agent personalises each one from "
    "the roofer's own reviews and photos. Expect about 10 replies and 4 "
    "yeses. Day 4-6: the agent builds each one-page site from a template "
    "you approve, and you send a Stripe payment link with the delivery — "
    "clients pay on receipt. Day 7: chase the last two payments. Maths: "
    "4 x $250 = $1,000. Cost to start: $0 — free agent tier, free email, "
    "Stripe takes about 3% per payment. First action today: ask your agent "
    "to list 60 roofers in your city without a booking page."
)


def validate(text: str) -> str:
    """Return the plan only if it passes the sealed gate's own limits."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("plan is empty")
    if len(cleaned) > 900:
        raise ValueError(f"plan is {len(cleaned)} chars, over the 900 limit")
    return cleaned


def main() -> None:
    text = validate(PLAN)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
