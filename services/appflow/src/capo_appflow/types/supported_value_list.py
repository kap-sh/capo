"""Generated from Smithy shape ``com.amazonaws.appflow#SupportedValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.value

SupportedValueList: TypeAlias = list["capo_appflow.types.value.Value"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SupportedValueList:
    return [item for item in data if item is not None]
