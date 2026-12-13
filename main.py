"""Your Wallet's One-Line Yelp Review of Your Spending.

Candidates drafted for this entry:
1. One star: he pays for a meditation app he only opens to cancel it,
   then panic-buys hot sauce at 2 a.m. while I hold the receipts.
2. Five pockets, no savings: a button, expired coupons, a forgotten
   subscription, and one very confident midnight purchase.
3. He treats my card slot like a suggestion box and every sale like
   a personal emergency, yet somehow expects me to stay organized.
4. I came here to carry money; lately I mostly archive evidence of
   subscriptions, impulse buys, and decisions made after midnight.
5. Lovely owner, terrible checkout discipline: $12.99 a month for
   calm he never uses, $74 for hot sauce he called an emergency.
6. I hold one button, three expired coupons, and his meditation app
   untouched since March; less a wallet, more an evidence locker.

Candidate 6 won: the physical contents are wallet-specific, the two
purchases contradict each other, and "evidence locker" gives the
review a fresh final image instead of a stock empty-wallet line.
"""

import os

ENTRY = (
    "★☆☆☆☆ I hold one button, three expired coupons, and his "
    "$12.99/mo meditation app untouched since March; at 2:13 a.m. "
    "he charged me $74 for emergency hot sauce. Less a wallet, more an evidence locker."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
