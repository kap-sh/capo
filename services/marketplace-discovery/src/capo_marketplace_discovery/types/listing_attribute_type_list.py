"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingAttributeTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_attribute_type

ListingAttributeTypeList: TypeAlias = list[
    "capo_marketplace_discovery.types.listing_attribute_type.ListingAttributeType"
]


# --- restJson1 ser/de ---
def serialize_json(value: ListingAttributeTypeList) -> list:
    import capo_marketplace_discovery.types.listing_attribute_type

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.listing_attribute_type.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ListingAttributeTypeList:
    import capo_marketplace_discovery.types.listing_attribute_type

    out: ListingAttributeTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.listing_attribute_type.deserialize_json(
                item
            )
        )
    return out
