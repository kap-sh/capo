"""Generated from Smithy shape ``com.amazonaws.iotevents#DescribeDetectorModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.detector_model


class DescribeDetectorModelResponse(TypedDict, closed=True):
    detector_model: NotRequired["capo_iot_events.types.detector_model.DetectorModel"]
    """<p>Information about the detector model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDetectorModelResponse:
    out: DescribeDetectorModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("detectorModel") is not None:
        import capo_iot_events.types.detector_model

        out["detector_model"] = capo_iot_events.types.detector_model._deserialize_json(
            data["detectorModel"]
        )
    return out
