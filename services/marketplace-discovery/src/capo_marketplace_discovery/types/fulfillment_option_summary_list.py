"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#FulfillmentOptionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.fulfillment_option_summary

FulfillmentOptionSummaryList: TypeAlias = list[
    "capo_marketplace_discovery.types.fulfillment_option_summary.FulfillmentOptionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FulfillmentOptionSummaryList:
    import capo_marketplace_discovery.types.fulfillment_option_summary

    out: FulfillmentOptionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.fulfillment_option_summary._deserialize_json(
                item
            )
        )
    return out
