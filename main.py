import os

ENTRY = (
    "Sorry boss, I can't come in — my germs have unionized, "
    "gone on strike, and are picketing my front door demanding sick pay."
)


def main():
    text = ENTRY + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError:
            pass
    fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(fallback, exist_ok=True)
    with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
