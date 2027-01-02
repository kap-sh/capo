"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetDeleteEventsByEventTypeStatusResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.async_job_status
    import capo_frauddetector.types.identifier


class GetDeleteEventsByEventTypeStatusResult(TypedDict, closed=True):
    event_type_name: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p>The event type name.</p>"""
    events_deletion_status: NotRequired[
        "capo_frauddetector.types.async_job_status.AsyncJobStatus"
    ]
    """<p>The deletion status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDeleteEventsByEventTypeStatusResult:
    out: GetDeleteEventsByEventTypeStatusResult = {}  # type: ignore[typeddict-item]
    if data.get("eventTypeName") is not None:
        out["event_type_name"] = data["eventTypeName"]
    if data.get("eventsDeletionStatus") is not None:
        import capo_frauddetector.types.async_job_status

        out["events_deletion_status"] = (
            capo_frauddetector.types.async_job_status._deserialize_aws_json_1_1(
                data["eventsDeletionStatus"]
            )
        )
    return out
