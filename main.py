import os

ENTRY = (
    "Mayo 5g each outer face of two 45g sourdough slices; fill 40g grated "
    "cheddar, 30g mozzarella, 20g Gruyère (1:1 cheese:bread), 150°C "
    "3min/side, 130°C if darkening—edges shatter, centre pulls glossy."
)


def main():
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
