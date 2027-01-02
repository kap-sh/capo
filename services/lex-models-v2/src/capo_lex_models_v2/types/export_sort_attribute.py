"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ExportSortAttribute``."""

from typing import Literal, TypeAlias

ExportSortAttribute: TypeAlias = Literal["LastUpdatedDateTime",]


# --- restJson1 ser/de ---
def _serialize_json(value: ExportSortAttribute) -> str:
    return value
