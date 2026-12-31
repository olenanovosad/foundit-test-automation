"""Centralize project paths to avoid duplicating file locations
across database utilities and setup scripts.
"""

from pathlib import Path

# Locate the project root directory.
ROOT_PATH = Path(__file__).resolve().parent.parent.parent

# Define shared database and schema locations.
DB_PATH = ROOT_PATH / "application" / "foundit-test.db"
SCHEMA_PATH = ROOT_PATH / "application" / "schema.sql"
