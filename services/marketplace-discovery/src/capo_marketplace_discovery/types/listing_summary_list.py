"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_summary

ListingSummaryList: TypeAlias = list[
    "capo_marketplace_discovery.types.listing_summary.ListingSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListingSummaryList:
    import capo_marketplace_discovery.types.listing_summary

    out: ListingSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.listing_summary._deserialize_json(item)
        )
    return out
