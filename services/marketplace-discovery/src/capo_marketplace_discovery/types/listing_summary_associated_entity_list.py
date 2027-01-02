"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingSummaryAssociatedEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_summary_associated_entity

ListingSummaryAssociatedEntityList: TypeAlias = list[
    "capo_marketplace_discovery.types.listing_summary_associated_entity.ListingSummaryAssociatedEntity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListingSummaryAssociatedEntityList:
    import capo_marketplace_discovery.types.listing_summary_associated_entity

    out: ListingSummaryAssociatedEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.listing_summary_associated_entity._deserialize_json(
                item
            )
        )
    return out
