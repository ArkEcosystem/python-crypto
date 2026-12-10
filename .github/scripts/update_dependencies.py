"""Bump each "package>=x.y.z" minimum in setup.py to the currently installed version.

Install the latest dependencies first (e.g. `pip install .[dev]` in a fresh venv).
"""
import re
from importlib.metadata import version
from pathlib import Path

SETUP_PATH = Path(__file__).resolve().parents[2] / 'setup.py'
REQUIREMENT_PATTERN = re.compile(r"'(?P<name>[A-Za-z0-9._-]+)>=[^']+'")


def bump_requirement(match):
    return f"'{match['name']}>={version(match['name'])}'"


def main():
    SETUP_PATH.write_text(REQUIREMENT_PATTERN.sub(bump_requirement, SETUP_PATH.read_text()))


if __name__ == '__main__':
    main()
