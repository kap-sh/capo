"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingAttributeResultsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_attribute_results

ListingAttributeResultsList: TypeAlias = list[
    "capo_marketplace_discovery.types.listing_attribute_results.ListingAttributeResults"
]


# --- restJson1 ser/de ---
def serialize_json(value: ListingAttributeResultsList) -> list:
    import capo_marketplace_discovery.types.listing_attribute_results

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.listing_attribute_results.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> ListingAttributeResultsList:
    import capo_marketplace_discovery.types.listing_attribute_results

    out: ListingAttributeResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.listing_attribute_results.deserialize_json(
                item
            )
        )
    return out
