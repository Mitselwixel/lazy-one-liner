"""Write the one-line lazy joke to the make.fun output file."""

import os


JOKE = (
    "I set fourteen alarms so I could lose the same argument "
    "with myself every nine minutes until noon."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
