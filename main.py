import os

ENTRY = (
    "I\'m not judging the 2 a.m. cheese; I\'m judging you "
    "whispering \"just a little\" to an entire block.\n"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY
    line = written.rstrip("\n")
    assert "\n" not in line
    assert 1 <= len(line) <= 280


if __name__ == "__main__":
    main()
