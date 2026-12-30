"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseOptionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.purchase_option_summary

PurchaseOptionSummaryList: TypeAlias = list[
    "capo_marketplace_discovery.types.purchase_option_summary.PurchaseOptionSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PurchaseOptionSummaryList:
    import capo_marketplace_discovery.types.purchase_option_summary

    out: PurchaseOptionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.purchase_option_summary.deserialize_json(
                item
            )
        )
    return out
