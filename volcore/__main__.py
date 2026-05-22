import argparse
import sys

from .generator import word_to_csv


def main():
    p = argparse.ArgumentParser(
        prog="volcore",
        description="Generate light-control CSV for a word.",
    )
    p.add_argument("word", help="Word to display (one letter per second)")
    p.add_argument("-o", "--output", help="Output CSV file (default: stdout)")
    p.add_argument(
        "--start",
        default="2026-01-01T00:00:00Z",
        help="Start timestamp (ISO 8601, default: 2026-01-01T00:00:00Z)",
    )
    args = p.parse_args()
    try:
        csv = word_to_csv(args.word, start=args.start)
    except KeyError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    if args.output:
        with open(args.output, "w") as f:
            f.write(csv)
    else:
        sys.stdout.write(csv)


if __name__ == "__main__":
    main()
