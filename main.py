"""One-line pancake recipe entry for make.fun."""

import os

ENTRY_LINE = (
    "180g flour, 10g sugar, 8g baking powder, 240ml milk, 1 egg, "
    "20g melted butter; rest 5 min, 90 sec per side — tall, tender, golden."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()