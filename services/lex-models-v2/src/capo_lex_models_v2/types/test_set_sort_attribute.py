"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestSetSortAttribute``."""

from typing import Literal, TypeAlias

TestSetSortAttribute: TypeAlias = Literal[
    "TestSetName",
    "LastUpdatedDateTime",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestSetSortAttribute) -> str:
    return value
