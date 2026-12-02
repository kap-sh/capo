"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseIndicatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.purchase_indicator

PurchaseIndicatorList: TypeAlias = list[
    "capo_marketplace_discovery.types.purchase_indicator.PurchaseIndicator"
]


# --- restJson1 ser/de ---
def serialize_json(value: PurchaseIndicatorList) -> list:
    import capo_marketplace_discovery.types.purchase_indicator

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.purchase_indicator.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> PurchaseIndicatorList:
    import capo_marketplace_discovery.types.purchase_indicator

    out: PurchaseIndicatorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.purchase_indicator.deserialize_json(item)
        )
    return out
