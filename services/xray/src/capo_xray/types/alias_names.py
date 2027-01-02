"""Generated from Smithy shape ``com.amazonaws.xray#AliasNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.string

AliasNames: TypeAlias = list["capo_xray.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AliasNames:
    return [item for item in data if item is not None]
