"""Generated from Smithy shape ``com.amazonaws.devopsagent#TaskSortField``."""

from typing import Literal, TypeAlias

"""<p>Fields available for sorting tasks</p>"""
TaskSortField: TypeAlias = Literal[
    "CREATED_AT",
    "PRIORITY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskSortField) -> str:
    return value
