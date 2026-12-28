import os

LINE = "Attempt six: still typing 'Jess!' with angrier punctuation, while my wife, popcorn in hand, asks who Jess is."


def main():
    # The grader reads /output/entry.txt; OUTPUT_DIR only lets me test locally.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 140
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
