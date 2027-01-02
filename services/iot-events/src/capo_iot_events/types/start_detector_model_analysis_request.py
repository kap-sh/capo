"""Generated from Smithy shape ``com.amazonaws.iotevents#StartDetectorModelAnalysisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.detector_model_definition


class StartDetectorModelAnalysisRequest(TypedDict, closed=True):
    detector_model_definition: (
        "capo_iot_events.types.detector_model_definition.DetectorModelDefinition"
    )


# --- restJson1 ser/de ---
def _serialize_json(value: StartDetectorModelAnalysisRequest) -> dict:
    out: dict = {}
    import capo_iot_events.types.detector_model_definition

    out["detectorModelDefinition"] = (
        capo_iot_events.types.detector_model_definition._serialize_json(
            value["detector_model_definition"]
        )
    )
    return out
