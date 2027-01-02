"""Generated from Smithy shape ``com.amazonaws.datazone#NotebookStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a notebook in Amazon SageMaker Unified Studio.</p>"""
NotebookStatus: TypeAlias = Literal[
    "ACTIVE",
    "ARCHIVED",
    "SYNC_IN_PROGRESS",
    "SYNC_FAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotebookStatus) -> str:
    return value


def _deserialize_json(data: str) -> NotebookStatus:
    return cast(NotebookStatus, data)
