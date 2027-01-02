"""Generated from Smithy shape ``com.amazonaws.elementalinference#FeedSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elementalinference.types.feed_summary

FeedSummaryList: TypeAlias = list[
    "capo_elementalinference.types.feed_summary.FeedSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FeedSummaryList:
    import capo_elementalinference.types.feed_summary

    out: FeedSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elementalinference.types.feed_summary._deserialize_json(item))
    return out
