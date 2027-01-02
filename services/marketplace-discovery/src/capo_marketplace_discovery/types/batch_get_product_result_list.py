"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetProductResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.get_product_result

BatchGetProductResultList: TypeAlias = list[
    "capo_marketplace_discovery.types.get_product_result.GetProductResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetProductResultList:
    import capo_marketplace_discovery.types.get_product_result

    out: BatchGetProductResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.get_product_result._deserialize_json(item)
        )
    return out
