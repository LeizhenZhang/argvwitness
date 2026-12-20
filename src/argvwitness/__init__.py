"""Compare trusted command-line parsers against saved argument arrays."""

__version__ = "0.1.0"

from .compare import Comparison, Parsed, ParseOutcome, compare, compare_many

__all__ = ["Comparison", "ParseOutcome", "Parsed", "compare", "compare_many"]
