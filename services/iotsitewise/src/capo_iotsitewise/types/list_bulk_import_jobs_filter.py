"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListBulkImportJobsFilter``."""

from typing import Literal, TypeAlias

ListBulkImportJobsFilter: TypeAlias = Literal[
    "ALL",
    "PENDING",
    "RUNNING",
    "CANCELLED",
    "FAILED",
    "COMPLETED_WITH_FAILURES",
    "COMPLETED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListBulkImportJobsFilter) -> str:
    return value
