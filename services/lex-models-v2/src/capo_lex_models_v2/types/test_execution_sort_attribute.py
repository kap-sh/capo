"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestExecutionSortAttribute``."""

from typing import Literal, TypeAlias

TestExecutionSortAttribute: TypeAlias = Literal[
    "TestSetName",
    "CreationDateTime",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestExecutionSortAttribute) -> str:
    return value
