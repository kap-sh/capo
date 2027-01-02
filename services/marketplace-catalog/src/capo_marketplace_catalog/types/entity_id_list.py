"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#EntityIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resource_id

EntityIdList: TypeAlias = list["capo_marketplace_catalog.types.resource_id.ResourceId"]


# --- restJson1 ser/de ---
def _serialize_json(value: EntityIdList) -> list:
    return list(value)
