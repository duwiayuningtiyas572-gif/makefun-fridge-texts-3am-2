import os

ENTRY = (
    "3:08am. You hid Dan's last 3 dumplings behind baking soda, "
    "whispered 'mine now,' never to me. I moved them to the door. "
    "He's eating them with your chopsticks."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
