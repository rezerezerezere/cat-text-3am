# The funniest one-line text your cat would send you at 3 A.M.
import os

ROOT = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    with open(os.path.join(ROOT, "entry.txt"), encoding="utf-8") as f:
        line = f.read().strip()
    assert line and "\n" not in line, "exactly one line"
    assert len(line) <= 120, f"at most 120 characters, got {len(line)}"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
