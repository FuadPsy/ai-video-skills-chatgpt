#!/usr/bin/env python3
"""Copy selected portable skills to a real Codex project or user scope; dry-run by default."""
from argparse import ArgumentParser
from pathlib import Path
import shutil
import sys

SRC = Path(__file__).resolve().parents[1] / "skills"

def main():
    p = ArgumentParser(description=__doc__)
    scope = p.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", type=Path, help="Existing project root")
    scope.add_argument("--user", action="store_true", help="Personal Codex scope: ~/.agents/skills")
    p.add_argument("--skill", action="append", help="Install only this skill; repeat as needed")
    p.add_argument("--apply", action="store_true", help="Actually copy (default: dry run)")
    p.add_argument("--replace", action="store_true", help="Replace existing skills when explicitly requested")
    a = p.parse_args()
    if a.project:
        root = a.project.expanduser().resolve()
        if not root.is_dir():
            p.error(f"Project directory does not exist: {root}")
    else:
        root = Path.home()
    out = root / ".agents" / "skills"
    available = {x.name:x for x in SRC.iterdir() if (x / "SKILL.md").is_file()}
    names = sorted(set(a.skill or available))
    bad = [n for n in names if n not in available]
    if bad:
        p.error("Unknown skills: " + ", ".join(bad))
    for n in names:
        target = out / n
        if target.is_symlink():
            p.error(f"Refusing symlink destination: {target}")
        status = "REPLACE" if target.exists() and a.replace else "SKIP (exists)" if target.exists() else "CREATE"
        print(f"{status}: {target}")
        if not a.apply or status == "SKIP (exists)":
            continue
        if target.exists():
            # --replace is explicit authorization; preserve previous directory as a backup.
            from datetime import datetime
            suffix = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
            backup_root = root / ".agents" / "skill-backups"
            backup_root.mkdir(parents=True, exist_ok=True)
            backup = backup_root / f"{n}-{suffix}"
            target.rename(backup)
            try:
                shutil.copytree(available[n], target)
            except Exception:
                if target.exists():
                    shutil.rmtree(target)
                backup.rename(target)
                raise
            print(f"  Backup: {backup}")
        else:
            out.mkdir(parents=True, exist_ok=True)
            shutil.copytree(available[n], target)
        if not (target/"SKILL.md").is_file():
            raise RuntimeError(f"Install verification failed: {target}")
    if not a.apply:
        print("Dry run only. Pass --apply to copy.")

if __name__ == "__main__":
    main()
