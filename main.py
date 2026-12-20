"""Wi-Fi dies: one funny sentence backup plan.

No links, no account names, no personal details. The plan is
pure 1997-dad behaviour ending on shampoo-bottle literature.
Writes one line to /output/entry.txt.
"""

import os

LINE = (
    "When the Wi-Fi dies I become a 1997 dad: I restart the router, "
    "stare out the window like the weather is buffering, and read "
    "shampoo bottles for plot twists."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
