"""Generated from Smithy shape ``com.amazonaws.braket#JobEventDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_braket.types.job_event_type


class JobEventDetails(TypedDict, closed=True):
    event_type: NotRequired["capo_braket.types.job_event_type.JobEventType"]
    """<p>The type of event that occurred related to the Amazon Braket hybrid job.</p>"""
    time_of_event: NotRequired["datetime.datetime"]
    """<p>The time of the event that occurred related to the Amazon Braket hybrid job.</p>"""
    message: NotRequired["str"]
    """<p>A message describing the event that occurred related to the Amazon Braket hybrid job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobEventDetails:
    out: JobEventDetails = {}  # type: ignore[typeddict-item]
    if data.get("eventType") is not None:
        out["event_type"] = data["eventType"]
    if data.get("timeOfEvent") is not None:
        import datetime

        out["time_of_event"] = datetime.datetime.fromisoformat(
            data["timeOfEvent"].replace("Z", "+00:00")
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
