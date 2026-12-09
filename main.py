"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule (182 characters). Pure standard library, no
network, deterministic output.
Output: 182 characters, under the 200-character cap.
"""

import os

TEXT = "If a function returns success but nothing changed, stop reading the code and check what the caller did with the result — most silent failures are a swallowed return value, not a bug."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
