"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetDeleteEventsByEventTypeStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.identifier


class GetDeleteEventsByEventTypeStatusRequest(TypedDict, closed=True):
    event_type_name: "capo_frauddetector.types.identifier.identifier"
    """<p>Name of event type for which to get the deletion status.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDeleteEventsByEventTypeStatusRequest) -> dict:
    out: dict = {}
    out["eventTypeName"] = value["event_type_name"]
    return out
