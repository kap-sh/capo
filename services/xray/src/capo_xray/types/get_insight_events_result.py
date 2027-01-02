"""Generated from Smithy shape ``com.amazonaws.xray#GetInsightEventsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.insight_event_list
    import capo_xray.types.token


class GetInsightEventsResult(TypedDict, closed=True):
    insight_events: NotRequired["capo_xray.types.insight_event_list.InsightEventList"]
    """<p>A detailed description of the event. This includes the time of the event, client and root cause impact statistics, and the top anomalous service at the time of the event.</p>"""
    next_token: NotRequired["capo_xray.types.token.Token"]
    """<p>Use this token to retrieve the next page of insight events.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInsightEventsResult:
    out: GetInsightEventsResult = {}  # type: ignore[typeddict-item]
    if data.get("InsightEvents") is not None:
        import capo_xray.types.insight_event_list

        out["insight_events"] = capo_xray.types.insight_event_list._deserialize_json(
            data["InsightEvents"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
