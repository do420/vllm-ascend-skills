"""Link the chosen skills to a Codex installation without replacing existing directories."""
import argparse
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def install(destination, names, copy=False):
    import shutil
    sources = {d.name: d for d in (ROOT / "skills").iterdir() if (d / "SKILL.md").is_file()}
    requested = sorted(set(names or sources))
    invalid = set(requested) - set(sources)
    if invalid:
        raise ValueError("One or more skill IDs were not found.")
    destination.mkdir(parents=True, exist_ok=True)
    conflicts = []
    for name in requested:
        target, src = destination / name, sources[name]
        if target.is_symlink() and target.resolve() == src:
            continue
        if target.is_symlink() or target.exists():
            conflicts.append(name)
    if conflicts:
        raise ValueError(f"No files changed. Resolve {len(conflicts)} installation conflicts privately.")
    for name in requested:
        target = destination / name
        if target.is_symlink():
            continue
        if copy:
            shutil.copytree(sources[name], target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        else:
            target.symlink_to(sources[name], target_is_directory=True)
    print(f"{len(requested)} skills available")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("names", nargs="*", help="Skill identifiers. Defaults to the full set.")
    cli.add_argument("--copy", action="store_true", help="Copy instead of linking. Copies do not follow updates.")
    cli.add_argument("--dest", type=Path,
                     default=Path(os.getenv("CODEX_HOME") or Path.home() / ".codex") / "skills")
    args = cli.parse_args()
    try:
        install(args.dest.expanduser(), args.names, args.copy)
    except OSError:
        sys.exit("Check the installation destination privately.")
    except ValueError as exc:
        sys.exit(str(exc))
