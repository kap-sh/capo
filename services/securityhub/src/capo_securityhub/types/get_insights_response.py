"""Generated from Smithy shape ``com.amazonaws.securityhub#GetInsightsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.insight_list
    import capo_securityhub.types.next_token


class GetInsightsResponse(TypedDict, closed=True):
    insights: NotRequired["capo_securityhub.types.insight_list.InsightList"]
    """<p>The insights returned by the operation.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInsightsResponse:
    out: GetInsightsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Insights") is not None:
        import capo_securityhub.types.insight_list

        out["insights"] = capo_securityhub.types.insight_list._deserialize_json(
            data["Insights"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
