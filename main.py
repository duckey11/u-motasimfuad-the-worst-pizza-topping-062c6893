"""Entry for make.fun bounty "The Worst Pizza Topping".

The joke: a pizzeria owner proudly pitches live goldfish as a pizza
topping, escalating from a novelty gimmick (a dozen fish swimming in
ranch on the slice) to a revolt (they unionize) and landing on the
twist that the topping was never food at all: the health inspector
rules goldfish are pets, so the pizza is now legally a petting zoo.
"""

ENTRY = (
    "Try Marco's new topping: 12 live goldfish doing synchronized laps in a kiddie pool "
    "of ranch on your pizza. They splash, they unionize, and the health "
    "inspector just ruled goldfish are pets, not food."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
