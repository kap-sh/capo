"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#EntitySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.entity_summary

EntitySummaryList: TypeAlias = list[
    "capo_marketplace_catalog.types.entity_summary.EntitySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EntitySummaryList:
    import capo_marketplace_catalog.types.entity_summary

    out: EntitySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.entity_summary._deserialize_json(item)
        )
    return out
