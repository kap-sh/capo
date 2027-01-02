"""Generated from Smithy shape ``com.amazonaws.xray#GetInsightImpactGraphResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.insight_id
    import capo_xray.types.insight_impact_graph_service_list
    import capo_xray.types.timestamp
    import capo_xray.types.token


class GetInsightImpactGraphResult(TypedDict, closed=True):
    insight_id: NotRequired["capo_xray.types.insight_id.InsightId"]
    """<p>The insight's unique identifier.</p>"""
    start_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The provided start time.</p>"""
    end_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The provided end time. </p>"""
    service_graph_start_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The time, in Unix seconds, at which the service graph started.</p>"""
    service_graph_end_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The time, in Unix seconds, at which the service graph ended.</p>"""
    services: NotRequired[
        "capo_xray.types.insight_impact_graph_service_list.InsightImpactGraphServiceList"
    ]
    """<p>The Amazon Web Services instrumented services related to the insight.</p>"""
    next_token: NotRequired["capo_xray.types.token.Token"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInsightImpactGraphResult:
    out: GetInsightImpactGraphResult = {}  # type: ignore[typeddict-item]
    if data.get("InsightId") is not None:
        out["insight_id"] = data["InsightId"]
    if data.get("StartTime") is not None:
        import capo_xray.types.timestamp

        out["start_time"] = capo_xray.types.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_xray.types.timestamp

        out["end_time"] = capo_xray.types.timestamp._deserialize_json(data["EndTime"])
    if data.get("ServiceGraphStartTime") is not None:
        import capo_xray.types.timestamp

        out["service_graph_start_time"] = capo_xray.types.timestamp._deserialize_json(
            data["ServiceGraphStartTime"]
        )
    if data.get("ServiceGraphEndTime") is not None:
        import capo_xray.types.timestamp

        out["service_graph_end_time"] = capo_xray.types.timestamp._deserialize_json(
            data["ServiceGraphEndTime"]
        )
    if data.get("Services") is not None:
        import capo_xray.types.insight_impact_graph_service_list

        out["services"] = (
            capo_xray.types.insight_impact_graph_service_list._deserialize_json(
                data["Services"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
