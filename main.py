"""Taste of Home: One Line, One Trick.

Writes a single home recipe line naming a dish and the one trick
that makes it taste like home.
"""

LINE = (
    "Grandma's rendang: start the slow-braised beef with one spoon of "
    "dark, glossy, chili-stained coconut oil saved from her last batch, "
    "so it tastes older than the argument we're still not having."
)


def main() -> None:
    import os

    text = LINE.strip()
    assert 1 <= len(text) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
