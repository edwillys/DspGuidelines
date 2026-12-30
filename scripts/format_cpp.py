"""Check or apply C/C++ formatting, and enforce the file length limit.

Run it from the root of the repository to check.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

from common import ScriptError, find_tool

STYLE_FILE = Path(__file__).resolve().parents[1] / "cpp" / ".clang-format"
EXTENSIONS = {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx"}
MAX_LINES = 1000


def find_sources(root, directories):
    return sorted(
        path
        for directory in directories
        for path in (root / directory).rglob("*")
        if path.suffix.lower() in EXTENSIONS and path.is_file()
    )


def find_long_files(sources):
    counts = ((path, len(path.read_bytes().splitlines())) for path in sources)
    return [(path, count) for path, count in counts if count > MAX_LINES]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="report problems, change nothing")
    mode.add_argument("--format", action="store_true", help="format the files in place")
    parser.add_argument("directories", nargs="+", help="source directories, such as src and test")
    args = parser.parse_args()

    # CLANG_FORMAT selects a specific clang-format command.
    override = os.environ.get("CLANG_FORMAT")
    formatter = find_tool(override) if override else find_tool("clang-format", "clang-format-18")
    root = Path.cwd()
    sources = find_sources(root, args.directories)
    if not sources:
        raise ScriptError(f"No C/C++ source files found under {', '.join(args.directories)}.")

    options = ("--dry-run", "--Werror") if args.check else ("-i",)
    # Relative paths keep the command short enough for Windows.
    names = [str(path.relative_to(root)) for path in sources]
    status = subprocess.run([formatter, f"--style=file:{STYLE_FILE}", *options, *names]).returncode

    long_files = find_long_files(sources)
    for path, count in long_files:
        name = path.relative_to(root).as_posix()
        print(f"{name}:1:1: error: {count} lines; the limit is {MAX_LINES}", file=sys.stderr)
    return 1 if status or long_files else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ScriptError as error:
        sys.exit(f"error: {error}")
