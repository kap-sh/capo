"""Generated from Smithy shape ``com.amazonaws.xray#GetInsightSummariesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.insight_summary_list
    import capo_xray.types.token


class GetInsightSummariesResult(TypedDict, closed=True):
    insight_summaries: NotRequired[
        "capo_xray.types.insight_summary_list.InsightSummaryList"
    ]
    """<p>The summary of each insight within the group matching the provided filters. The summary contains the InsightID, start and end time, the root cause service, the root cause and client impact statistics, the top anomalous services, and the status of the insight.</p>"""
    next_token: NotRequired["capo_xray.types.token.Token"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInsightSummariesResult:
    out: GetInsightSummariesResult = {}  # type: ignore[typeddict-item]
    if data.get("InsightSummaries") is not None:
        import capo_xray.types.insight_summary_list

        out["insight_summaries"] = (
            capo_xray.types.insight_summary_list._deserialize_json(
                data["InsightSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
