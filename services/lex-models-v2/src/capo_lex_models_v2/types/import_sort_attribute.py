"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ImportSortAttribute``."""

from typing import Literal, TypeAlias

ImportSortAttribute: TypeAlias = Literal["LastUpdatedDateTime",]


# --- restJson1 ser/de ---
def _serialize_json(value: ImportSortAttribute) -> str:
    return value
