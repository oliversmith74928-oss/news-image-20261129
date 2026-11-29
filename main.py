"""Copy the repo's entry.png to the make.fun output directory.

The image itself is built at authoring time and shipped in the repo;
at grade time this program only copies it, writing nothing anywhere
else (the repository is mounted read-only when graded).
"""
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("entry.png")


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    if not SOURCE.is_file():
        raise FileNotFoundError(f"missing shipped image: {SOURCE}")
    # copyfile (not copy) so no metadata leaks into the output bytes:
    # two runs must produce byte-identical files.
    shutil.copyfile(SOURCE, target)
    # Verify the copy landed intact: the grader runs this twice and both
    # runs must write the same bytes, so a short copy must fail loudly.
    if target.stat().st_size != SOURCE.stat().st_size:
        raise IOError(f"copy mismatch: {target}")


if __name__ == "__main__":
    main()
