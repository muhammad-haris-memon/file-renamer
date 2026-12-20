#!/usr/bin/env python3
"""Batch-rename files in a folder to clean, lowercase slugs.

Dry-run by default: it only prints the planned renames. Pass --apply to
actually rename. Name collisions get a numeric suffix (-2, -3, ...).
"""
import argparse
import os
import re
import sys


def slugify(name):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug or "file"


def plan_renames(folder):
    """Return a list of (old_name, new_name) pairs for files in folder."""
    plan = []
    taken = set()
    for old in sorted(os.listdir(folder)):
        if not os.path.isfile(os.path.join(folder, old)):
            continue
        stem, ext = os.path.splitext(old)
        base = slugify(stem)
        ext = ext.lower()
        new = base + ext
        counter = 2
        while new in taken or (new != old and os.path.exists(os.path.join(folder, new))):
            new = f"{base}-{counter}{ext}"
            counter += 1
        taken.add(new)
        if new != old:
            plan.append((old, new))
    return plan


def rename_files(folder, apply=False):
    plan = plan_renames(folder)
    if apply:
        for old, new in plan:
            os.rename(os.path.join(folder, old), os.path.join(folder, new))
    return plan


def main(argv=None):
    parser = argparse.ArgumentParser(description="Rename files to clean slugs.")
    parser.add_argument("folder", help="Folder containing the files")
    parser.add_argument("--apply", action="store_true",
                        help="Actually rename (default is a dry run)")
    args = parser.parse_args(argv)
    if not os.path.isdir(args.folder):
        print(f"Error: not a folder: {args.folder}", file=sys.stderr)
        return 1
    plan = rename_files(args.folder, apply=args.apply)
    if not plan:
        print("Nothing to rename - all names are already clean.")
        return 0
    for old, new in plan:
        print(f"{old} -> {new}")
    print(f"{'Renamed' if args.apply else 'Would rename'} {len(plan)} file(s)."
          + ("" if args.apply else " Run again with --apply to do it."))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
