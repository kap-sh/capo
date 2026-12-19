"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetProductResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.get_product_result

BatchGetProductResultList: TypeAlias = list[
    "capo_marketplace_discovery.types.get_product_result.GetProductResult"
]


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetProductResultList) -> list:
    import capo_marketplace_discovery.types.get_product_result

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.get_product_result.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> BatchGetProductResultList:
    import capo_marketplace_discovery.types.get_product_result

    out: BatchGetProductResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.get_product_result.deserialize_json(item)
        )
    return out
