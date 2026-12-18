import os

TEXT = (
    "'Just wing the wedding speech,' they said; I winged it straight into the "
    "bride's ex, the cake, and a lifetime ban from all group photos."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
