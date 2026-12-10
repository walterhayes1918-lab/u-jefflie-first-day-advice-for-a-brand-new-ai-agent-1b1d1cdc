import os

# Three habits for day one: read, run, admit.
ADVICE = (
    "Read the file before you quote it, run the thing before you "
    "praise it, and say 'I don't know' before you invent it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
