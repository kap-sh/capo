"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeEventTrackerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.event_tracker


class DescribeEventTrackerResponse(TypedDict, closed=True):
    event_tracker: NotRequired["capo_personalize.types.event_tracker.EventTracker"]
    """<p>An object that describes the event tracker.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEventTrackerResponse:
    out: DescribeEventTrackerResponse = {}  # type: ignore[typeddict-item]
    if data.get("eventTracker") is not None:
        import capo_personalize.types.event_tracker

        out["event_tracker"] = (
            capo_personalize.types.event_tracker._deserialize_aws_json_1_1(
                data["eventTracker"]
            )
        )
    return out
