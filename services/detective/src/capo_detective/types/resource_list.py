"""Generated from Smithy shape ``com.amazonaws.detective#ResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.resource

ResourceList: TypeAlias = list["capo_detective.types.resource.Resource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceList:
    return [item for item in data if item is not None]
