"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ReviewSourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.review_source_summary

ReviewSourceSummaryList: TypeAlias = list[
    "capo_marketplace_discovery.types.review_source_summary.ReviewSourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReviewSourceSummaryList:
    import capo_marketplace_discovery.types.review_source_summary

    out: ReviewSourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.review_source_summary._deserialize_json(
                item
            )
        )
    return out
