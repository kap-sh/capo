"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseIndicatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.purchase_indicator

PurchaseIndicatorList: TypeAlias = list[
    "capo_marketplace_discovery.types.purchase_indicator.PurchaseIndicator"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PurchaseIndicatorList:
    import capo_marketplace_discovery.types.purchase_indicator

    out: PurchaseIndicatorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.purchase_indicator._deserialize_json(item)
        )
    return out
