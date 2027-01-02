"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseOptionAssociatedEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.purchase_option_associated_entity

PurchaseOptionAssociatedEntityList: TypeAlias = list[
    "capo_marketplace_discovery.types.purchase_option_associated_entity.PurchaseOptionAssociatedEntity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PurchaseOptionAssociatedEntityList:
    import capo_marketplace_discovery.types.purchase_option_associated_entity

    out: PurchaseOptionAssociatedEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.purchase_option_associated_entity._deserialize_json(
                item
            )
        )
    return out
