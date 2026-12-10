"""Moon's review of Earth: print the line, then save it."""
import os

ENTRY = (
    "Four stars: gorgeous oceans, dramatic weather, but the tenants "
    "keep launching fireworks at the landlord."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
