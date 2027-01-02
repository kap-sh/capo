"""Generated from Smithy shape ``com.amazonaws.eks#ListInsightsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.insight_summaries
    import capo_eks.types.string


class ListInsightsResponse(TypedDict, closed=True):
    insights: NotRequired["capo_eks.types.insight_summaries.InsightSummaries"]
    """<p>The returned list of insights.</p>"""
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListInsights</code> request. When the results of a <code>ListInsights</code> request exceed <code>maxResults</code>, you can use this value to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInsightsResponse:
    out: ListInsightsResponse = {}  # type: ignore[typeddict-item]
    if data.get("insights") is not None:
        import capo_eks.types.insight_summaries

        out["insights"] = capo_eks.types.insight_summaries._deserialize_json(
            data["insights"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
