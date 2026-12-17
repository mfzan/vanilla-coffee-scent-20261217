"""No. 9 Lobby Simmer Pot — a room-only vanilla-and-coffee simmer recipe (toasted beans, split pods, cinnamon, cardamom) with a frozen-cube refill trick for a warm hotel-lobby scent. Writes ENTRY verbatim to /output/entry.txt."""
import os

ENTRY = 'No. 9 Lobby — simmer pot. Toast 40g whole coffee beans dry 3 min until glossy; crack lightly. Add 750ml water, 2 split vanilla pods (or 10ml extract, added last), 1 cinnamon stick, 3 cardamom pods, 1 tsp cocoa nibs, pinch of salt. Simmer lowest heat 25 min, lid ajar; top up 100ml hot water hourly, max 3h. Refill trick: freeze strained liquid in cubes; melt 4 cubes + 300ml water next day. Scent: warm espresso softened by vanilla cream, faint spice-wood drydown — hotel lobby, no sweetness blast. Room use only.'


def main():
    assert ENTRY.strip(), "entry must not be empty"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
