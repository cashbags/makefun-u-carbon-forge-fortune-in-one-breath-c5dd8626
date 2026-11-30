"""Fortune in One Breath — entry program.

Writes exactly one fixed line to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The line is a constant in this file; the program only copies it out.
Verified: two local runs write byte-identical entry.txt, sha256
8839596d850b0511c5f797249add016a98efa9ae29b05602ce5058349ea27fda (71 bytes).
"""

import os

LINE = "Your notifications will wait; the evening you keep postponing will not."

# The gate allows 1-80 characters; refuse to write anything outside it
# rather than hand the judge an invalid entry.
assert 1 <= len(LINE) <= 80, "entry line outside the 1-80 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
