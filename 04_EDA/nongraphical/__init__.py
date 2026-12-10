"""Reusable non-graphical EDA; importing the package reads and writes no files.

pyproject.toml registers this package next to data_preparation, so after
`python -m pip install --no-deps --no-build-isolation -e .` both are importable
from any directory without changing sys.path.
"""

from .analyzer import NonGraphicalAnalyzer
from .tables import build_tables, prepare_data

__all__ = ["NonGraphicalAnalyzer", "build_tables", "prepare_data"]
