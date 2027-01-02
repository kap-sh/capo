"""Generated from Smithy shape ``com.amazonaws.personalize#ListEventTrackersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.event_trackers
    import capo_personalize.types.next_token


class ListEventTrackersResponse(TypedDict, closed=True):
    event_trackers: NotRequired["capo_personalize.types.event_trackers.EventTrackers"]
    """<p>A list of event trackers.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of event trackers (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEventTrackersResponse:
    out: ListEventTrackersResponse = {}  # type: ignore[typeddict-item]
    if data.get("eventTrackers") is not None:
        import capo_personalize.types.event_trackers

        out["event_trackers"] = (
            capo_personalize.types.event_trackers._deserialize_aws_json_1_1(
                data["eventTrackers"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
