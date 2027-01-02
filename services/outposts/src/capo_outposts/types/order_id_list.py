"""Generated from Smithy shape ``com.amazonaws.outposts#OrderIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.string

OrderIdList: TypeAlias = list["capo_outposts.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OrderIdList:
    return [item for item in data if item is not None]
