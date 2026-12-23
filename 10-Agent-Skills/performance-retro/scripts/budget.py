"""Read-only production budget check. All amounts must share the same unit."""
from decimal import Decimal, InvalidOperation
from argparse import ArgumentParser, ArgumentTypeError


def amount(value):
    try:
        number = Decimal(value)
    except InvalidOperation:
        raise ArgumentTypeError("Enter a number")
    if not number.is_finite() or number < 0:
        raise ArgumentTypeError("Use a finite nonnegative amount")
    return number


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cap", type=amount, required=True)
    parser.add_argument("--settled", nargs="+", type=amount, required=True,
                        help="Unique actual charges, including failed attempts")
    parser.add_argument("--reserved", nargs="+", type=amount, required=True,
                        help="Outstanding holds only. Enter 0 when none remain.")
    parser.add_argument("--accepted", type=int, required=True)
    parser.add_argument("--quote", type=amount, required=True)
    args = parser.parse_args()
    if args.accepted < 0:
        parser.error("Accepted count cannot be negative")
    spent = sum(args.settled)
    held = sum(args.reserved)
    balance = args.cap - spent - held
    print(f"Settled {spent} | Reserved {held} | Available {balance}")
    print("Settled per accepted final:", spent / args.accepted if args.accepted else "undefined")
    print("HOLD" if args.quote > balance else "Within cap, subject to approval")


if __name__ == "__main__":
    main()
