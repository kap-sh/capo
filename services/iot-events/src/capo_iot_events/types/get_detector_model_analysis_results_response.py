"""Generated from Smithy shape ``com.amazonaws.iotevents#GetDetectorModelAnalysisResultsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.analysis_results
    import capo_iot_events.types.next_token


class GetDetectorModelAnalysisResultsResponse(TypedDict, closed=True):
    analysis_results: NotRequired[
        "capo_iot_events.types.analysis_results.AnalysisResults"
    ]
    """<p>Contains information about one or more analysis results.</p>"""
    next_token: NotRequired["capo_iot_events.types.next_token.NextToken"]
    """<p>The token that you can use to return the next set of results, or <code>null</code> if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDetectorModelAnalysisResultsResponse:
    out: GetDetectorModelAnalysisResultsResponse = {}  # type: ignore[typeddict-item]
    if data.get("analysisResults") is not None:
        import capo_iot_events.types.analysis_results

        out["analysis_results"] = (
            capo_iot_events.types.analysis_results._deserialize_json(
                data["analysisResults"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
