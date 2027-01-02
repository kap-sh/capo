"""Generated from Smithy shape ``com.amazonaws.iotevents#DetectorModelSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.detector_model_description
    import capo_iot_events.types.detector_model_name
    import capo_iot_events.types.timestamp


class DetectorModelSummary(TypedDict, closed=True):
    detector_model_name: NotRequired[
        "capo_iot_events.types.detector_model_name.DetectorModelName"
    ]
    """<p>The name of the detector model.</p>"""
    detector_model_description: NotRequired[
        "capo_iot_events.types.detector_model_description.DetectorModelDescription"
    ]
    """<p>A brief description of the detector model.</p>"""
    creation_time: NotRequired["capo_iot_events.types.timestamp.Timestamp"]
    """<p>The time the detector model was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectorModelSummary:
    out: DetectorModelSummary = {}  # type: ignore[typeddict-item]
    if data.get("detectorModelName") is not None:
        out["detector_model_name"] = data["detectorModelName"]
    if data.get("detectorModelDescription") is not None:
        out["detector_model_description"] = data["detectorModelDescription"]
    if data.get("creationTime") is not None:
        import capo_iot_events.types.timestamp

        out["creation_time"] = capo_iot_events.types.timestamp._deserialize_json(
            data["creationTime"]
        )
    return out
