import os

ENTRY = (
    "3-min instant noodles tossed glossy in 2 tbsp peanut butter, soy, "
    "honey, sriracha, lime & noodle water; top 2 silky scrambled eggs, "
    "cool cucumber & peanuts (~28g protein, 5 min)."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
