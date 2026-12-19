"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ProductList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.discount_product

ProductList: TypeAlias = list[
    "capo_marketplace_discovery.types.discount_product.DiscountProduct"
]


# --- restJson1 ser/de ---
def serialize_json(value: ProductList) -> list:
    import capo_marketplace_discovery.types.discount_product

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.discount_product.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ProductList:
    import capo_marketplace_discovery.types.discount_product

    out: ProductList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.discount_product.deserialize_json(item)
        )
    return out
