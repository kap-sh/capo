"""Generated from Smithy shape ``com.amazonaws.opensearch#LimitValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.limit_value

LimitValueList: TypeAlias = list["capo_opensearch.types.limit_value.LimitValue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LimitValueList:
    return [item for item in data if item is not None]
