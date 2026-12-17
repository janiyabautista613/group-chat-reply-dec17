# SPDX-License-Identifier: MIT
"""Write the one reply that ends any group-chat argument.

Design: the line must stop the thread, not win it. So it makes
typing next the punishment: whoever speaks has to perform the
whole embarrassing argument for Grandma, screenshots and all.
Silence becomes the only winning move, and everyone laughs
at the image instead of defending their last message.
"""

from pathlib import Path

ENTRY = (
    "Pause. Whoever types next must explain this whole argument "
    "to Grandma, out loud, from the screenshots—typos included."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
