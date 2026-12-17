"""Entry for make.fun: The Funniest 2030 Prediction in One Line.

Writes one wholesome, realistic one-line 2030 prediction (1-160 chars)
to /output/entry.txt with mode 0644. Deterministic: no clock, no random,
no network, no input.
"""

import os
import stat

# Draft was the runner-up candidate (laundry robot folding 38 socks and
# presenting the missing one like trial evidence). Revised after scoring:
# the vacuum scene confesses the narrator's own embarrassing habit out loud,
# which the laundry line only implied.
# Final tightening: exact unreplaceable numbers (37 crumbs, 1:12 a.m.)
# replace the generic "my cracker crumbs", per the winning-joke playbook
# (specific scene + concrete numbers + verdict twist, 90-140 chars).
LINE = (
    "By 2030, my robot vacuum will follow 37 cracker crumbs to my bed "
    "at 1:12 a.m., then park like a tiny chaperone until I confess."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"entry must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
