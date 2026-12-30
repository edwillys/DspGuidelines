"""Helpers shared by the scripts."""

import shutil


class ScriptError(Exception):
    """An expected failure that is reported without a traceback."""


def find_tool(*names):
    """Return the path of the first of these commands that is installed."""
    for name in names:
        path = shutil.which(name)
        if path is not None:
            return path
    raise ScriptError(f"Required tool '{names[0]}' was not found on PATH.")
