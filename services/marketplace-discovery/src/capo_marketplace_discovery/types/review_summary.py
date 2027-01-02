"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ReviewSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.review_source_summary_list


class ReviewSummary(TypedDict, closed=True):
    review_source_summaries: "capo_marketplace_discovery.types.review_source_summary_list.ReviewSourceSummaryList"
    """<p>Review summaries from different sources, such as AWS Marketplace, G2, and PeerSpot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReviewSummary:
    out: ReviewSummary = {}  # type: ignore[typeddict-item]
    if data.get("reviewSourceSummaries") is not None:
        import capo_marketplace_discovery.types.review_source_summary_list

        out["review_source_summaries"] = (
            capo_marketplace_discovery.types.review_source_summary_list._deserialize_json(
                data["reviewSourceSummaries"]
            )
        )
    else:
        out["review_source_summaries"] = []
    return out
