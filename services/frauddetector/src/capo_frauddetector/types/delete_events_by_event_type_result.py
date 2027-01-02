"""Generated from Smithy shape ``com.amazonaws.frauddetector#DeleteEventsByEventTypeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.identifier
    import capo_frauddetector.types.string


class DeleteEventsByEventTypeResult(TypedDict, closed=True):
    event_type_name: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p>Name of event type for which to delete the events.</p>"""
    events_deletion_status: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The status of the delete request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteEventsByEventTypeResult:
    out: DeleteEventsByEventTypeResult = {}  # type: ignore[typeddict-item]
    if data.get("eventTypeName") is not None:
        out["event_type_name"] = data["eventTypeName"]
    if data.get("eventsDeletionStatus") is not None:
        out["events_deletion_status"] = data["eventsDeletionStatus"]
    return out
