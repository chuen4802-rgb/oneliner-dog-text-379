"""Write the one-line dog text for the make.fun bounty.

The dog has done a formal policy review, using the only research method
available to a dog: sitting on the couch for six hours. The deadpan
verdict, followed by the inevitable "also, walk?", is pure dog priorities.
"""

import os
from pathlib import Path

LINE = (
    "hi. i reviewed your no-dogs-on-the-couch policy by sitting on it "
    "for six hours. it does not work. also, walk?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in LINE, "entry must stay on one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
