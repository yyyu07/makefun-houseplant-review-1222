#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review.

Prints exactly one line: the annual performance review a houseplant
would file about its owner. If MAKEFUN_OUTPUT_DIR is set, the same
line is also written to output.txt inside that directory.
"""

import os

REVIEW = (
    "Annual performance review — Overall rating: Needs Improvement. "
    "Strengths: occasionally talks to me. "
    "Development areas: delivered zero water for nine days, provided "
    "inconsistent light, ignored three yellowing leaves, and took a "
    "two-week absence without assigning coverage. "
    "Self-assessment submitted: 'great plant parent' — not supported "
    "by evidence. "
    "Recommendation: Performance Improvement Plan, effective "
    "immediately, plus a watering can."
)


def main() -> None:
    print(REVIEW)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "output.txt"), "w", encoding="utf-8") as f:
            f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
