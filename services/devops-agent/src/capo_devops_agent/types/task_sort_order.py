"""Generated from Smithy shape ``com.amazonaws.devopsagent#TaskSortOrder``."""

from typing import Literal, TypeAlias

"""<p>Sort order options</p>"""
TaskSortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskSortOrder) -> str:
    return value
