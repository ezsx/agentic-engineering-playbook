"""Check stock after sequential webhook deliveries to one in-memory inventory."""

import argparse


def naive(deliveries):
    stock = 10
    for event_id, quantity in deliveries:
        stock -= quantity
    return stock


def fixed(deliveries):
    stock = 10
    seen = set()
    for event_id, quantity in deliveries:
        if event_id in seen:
            continue
        stock -= quantity
        seen.add(event_id)
    return stock


A = ("A", 3)
B = ("B", 3)

# The contract supplies expected stock independently of either implementation.
CASES = [
    ("single", [A], 7),
    ("retry", [A, A], 7),
    ("distinct", [A, B], 4),
    ("late retry", [A, B, A], 4),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--naive", action="store_true", help="run the original handler")
    args = parser.parse_args()
    handler = naive if args.naive else fixed

    print(f"{handler.__name__} | starting stock 10 | each event removes 3")
    failed = False
    for name, deliveries, expected in CASES:
        actual = handler(deliveries)
        matches = actual == expected
        if not matches:
            failed = True
        status = "PASS" if matches else "FAIL"
        sequence = " ".join(event_id for event_id, _ in deliveries)
        print(f"{status}  {name:10}  {sequence:5}  expected {expected}  actual {actual}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
