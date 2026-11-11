"""<What this automation does, in one line.>

Run from anywhere inside the repo:
    python Automations/<short-name>/run.py --dry-run
    python Automations/<short-name>/run.py
"""
import argparse
import sys
from pathlib import Path

# Find the shared helper next to this folder, wherever the repo lives.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "_shared"))
from repo_context import repo_info, repo_root  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry-run", action="store_true", help="show what would happen and change nothing")
    args = ap.parse_args()

    root = repo_root()
    info = repo_info()
    print(f"Repo: {info['slug'] or '(no GitHub remote)'} at {root}")

    # Write outputs only under the folder named in this automation's README, for example:
    # out_dir = root / "channels" / "<channel>" / "data"
    if args.dry_run:
        print("Dry run: nothing changed.")
        return
    # The real work goes here.


if __name__ == "__main__":
    main()
