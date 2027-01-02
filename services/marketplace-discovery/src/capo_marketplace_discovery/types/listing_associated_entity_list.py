"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingAssociatedEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_associated_entity

ListingAssociatedEntityList: TypeAlias = list[
    "capo_marketplace_discovery.types.listing_associated_entity.ListingAssociatedEntity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListingAssociatedEntityList:
    import capo_marketplace_discovery.types.listing_associated_entity

    out: ListingAssociatedEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.listing_associated_entity._deserialize_json(
                item
            )
        )
    return out
