"""Generated from Smithy shape ``com.amazonaws.iot#ListViolationEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.violation_events


class ListViolationEventsResponse(TypedDict, closed=True):
    violation_events: NotRequired["capo_iot.types.violation_events.ViolationEvents"]
    """<p>The security profile violation alerts issued for this account during the given time period, potentially filtered by security profile, behavior violated, or thing (device) violating.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListViolationEventsResponse:
    out: ListViolationEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("violationEvents") is not None:
        import capo_iot.types.violation_events

        out["violation_events"] = capo_iot.types.violation_events._deserialize_json(
            data["violationEvents"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
