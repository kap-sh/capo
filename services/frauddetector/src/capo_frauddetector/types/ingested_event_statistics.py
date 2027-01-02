"""Generated from Smithy shape ``com.amazonaws.frauddetector#IngestedEventStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.long
    import capo_frauddetector.types.time


class IngestedEventStatistics(TypedDict, closed=True):
    number_of_events: NotRequired["capo_frauddetector.types.long.Long"]
    """<p>The number of stored events.</p>"""
    event_data_size_in_bytes: NotRequired["capo_frauddetector.types.long.Long"]
    """<p>The total size of the stored events.</p>"""
    least_recent_event: NotRequired["capo_frauddetector.types.time.time"]
    """<p>The oldest stored event.</p>"""
    most_recent_event: NotRequired["capo_frauddetector.types.time.time"]
    """<p>The newest stored event.</p>"""
    last_updated_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>Timestamp of when the stored event was last updated. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IngestedEventStatistics:
    out: IngestedEventStatistics = {}  # type: ignore[typeddict-item]
    if data.get("numberOfEvents") is not None:
        out["number_of_events"] = data["numberOfEvents"]
    if data.get("eventDataSizeInBytes") is not None:
        out["event_data_size_in_bytes"] = data["eventDataSizeInBytes"]
    if data.get("leastRecentEvent") is not None:
        out["least_recent_event"] = data["leastRecentEvent"]
    if data.get("mostRecentEvent") is not None:
        out["most_recent_event"] = data["mostRecentEvent"]
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    return out
