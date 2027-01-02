"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResourceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resource_id

ResourceIdList: TypeAlias = list[
    "capo_marketplace_catalog.types.resource_id.ResourceId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceIdList:
    return [item for item in data if item is not None]
