"""No. 9 Lobby Simmer Pot — writes the entry text to /output/entry.txt."""
import os

ENTRY = 'No. 9 Lobby, a simmer-pot room scent. Toast 40g whole coffee beans dry for 3 minutes until glossy, then crack lightly. Add 750ml water, 2 split vanilla pods, 1 cinnamon stick, 3 cardamom pods and a pinch of salt. Simmer on the lowest heat 25 minutes, lid ajar. Scent: warm espresso softened by vanilla cream with a faint spice finish. Room use only.'


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
