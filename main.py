"""One dated Bitcoin call for Friday 18 Dec 2026.

Spot checked Monday 14 Dec 2026: about $47,670 (Coinbase),
with the prior day's high near $48,700 (Kraken 24h range).
The call drifts about 1% lower into expiry-day hedging.
"""
import os

CALL = (
    "Friday 18 Dec: BTC $47,180 \u2014 expiry-day dealer hedging "
    "holds it near the $47,000 strike after rejection at "
    "$48,700, with thin holiday bids."
)


def validate(call):
    """Gate is 1-160 UTF-8 chars; the call must carry one exact price."""
    assert 1 <= len(call) <= 160, len(call)
    assert call.count("$") == 3 and "18 Dec" in call
    assert "Friday" in call and "BTC" in call
    # One checkable number, no range and no two-way hedge.
    assert "%" not in call and "maybe" not in call.lower()
    assert call.split("$")[1].startswith("47,180")


def main():
    validate(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")
    print(CALL)


if __name__ == "__main__":
    main()
