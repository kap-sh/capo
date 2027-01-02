"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#EntityDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.entity_detail
    import capo_marketplace_catalog.types.entity_id

EntityDetails: TypeAlias = dict[
    "capo_marketplace_catalog.types.entity_id.EntityId",
    "capo_marketplace_catalog.types.entity_detail.EntityDetail",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EntityDetails:
    out: EntityDetails = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_marketplace_catalog.types.entity_detail

        out[key] = capo_marketplace_catalog.types.entity_detail._deserialize_json(value)
    return out
