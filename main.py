"""Write one debugging rule, one sentence under 200 characters, that helps developers and AI coding agents find and fix bugs faster, to /output/entry.txt.

One real trap (flaky, unreproducible failure) and one concrete move (freeze one variable at a time)."""

import os

LINE = "When a bug only appears sometimes, freeze one variable at a time: the flake dies the moment you stop changing two things at once."

MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
