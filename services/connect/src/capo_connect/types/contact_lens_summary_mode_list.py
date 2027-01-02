"""Generated from Smithy shape ``com.amazonaws.connect#ContactLensSummaryModeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.string

ContactLensSummaryModeList: TypeAlias = list["capo_connect.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactLensSummaryModeList:
    return [item for item in data if item is not None]
