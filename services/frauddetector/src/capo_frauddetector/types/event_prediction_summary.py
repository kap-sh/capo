"""Generated from Smithy shape ``com.amazonaws.frauddetector#EventPredictionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.identifier
    import capo_frauddetector.types.time
    import capo_frauddetector.types.whole_number_version_string


class EventPredictionSummary(TypedDict, closed=True):
    event_id: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p> The event ID. </p>"""
    event_type_name: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p> The event type. </p>"""
    event_timestamp: NotRequired["capo_frauddetector.types.time.time"]
    """<p> The timestamp of the event. </p>"""
    prediction_timestamp: NotRequired["capo_frauddetector.types.time.time"]
    """<p> The timestamp when the prediction was generated. </p>"""
    detector_id: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p> The detector ID. </p>"""
    detector_version_id: NotRequired[
        "capo_frauddetector.types.whole_number_version_string.wholeNumberVersionString"
    ]
    """<p> The detector version ID. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventPredictionSummary:
    out: EventPredictionSummary = {}  # type: ignore[typeddict-item]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    if data.get("eventTypeName") is not None:
        out["event_type_name"] = data["eventTypeName"]
    if data.get("eventTimestamp") is not None:
        out["event_timestamp"] = data["eventTimestamp"]
    if data.get("predictionTimestamp") is not None:
        out["prediction_timestamp"] = data["predictionTimestamp"]
    if data.get("detectorId") is not None:
        out["detector_id"] = data["detectorId"]
    if data.get("detectorVersionId") is not None:
        out["detector_version_id"] = data["detectorVersionId"]
    return out
