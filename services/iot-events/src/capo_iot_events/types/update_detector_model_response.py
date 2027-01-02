"""Generated from Smithy shape ``com.amazonaws.iotevents#UpdateDetectorModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.detector_model_configuration


class UpdateDetectorModelResponse(TypedDict, closed=True):
    detector_model_configuration: NotRequired[
        "capo_iot_events.types.detector_model_configuration.DetectorModelConfiguration"
    ]
    """<p>Information about how the detector model is configured.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDetectorModelResponse:
    out: UpdateDetectorModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("detectorModelConfiguration") is not None:
        import capo_iot_events.types.detector_model_configuration

        out["detector_model_configuration"] = (
            capo_iot_events.types.detector_model_configuration._deserialize_json(
                data["detectorModelConfiguration"]
            )
        )
    return out
