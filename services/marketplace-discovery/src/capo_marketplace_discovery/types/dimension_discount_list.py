"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DimensionDiscountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.dimension_discount

DimensionDiscountList: TypeAlias = list[
    "capo_marketplace_discovery.types.dimension_discount.DimensionDiscount"
]


# --- restJson1 ser/de ---
def serialize_json(value: DimensionDiscountList) -> list:
    import capo_marketplace_discovery.types.dimension_discount

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.dimension_discount.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> DimensionDiscountList:
    import capo_marketplace_discovery.types.dimension_discount

    out: DimensionDiscountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.dimension_discount.deserialize_json(item)
        )
    return out
