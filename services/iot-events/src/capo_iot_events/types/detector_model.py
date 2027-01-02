"""Generated from Smithy shape ``com.amazonaws.iotevents#DetectorModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.detector_model_configuration
    import capo_iot_events.types.detector_model_definition


class DetectorModel(TypedDict, closed=True):
    detector_model_definition: NotRequired[
        "capo_iot_events.types.detector_model_definition.DetectorModelDefinition"
    ]
    """<p>Information that defines how a detector operates.</p>"""
    detector_model_configuration: NotRequired[
        "capo_iot_events.types.detector_model_configuration.DetectorModelConfiguration"
    ]
    """<p>Information about how the detector is configured.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectorModel:
    out: DetectorModel = {}  # type: ignore[typeddict-item]
    if data.get("detectorModelDefinition") is not None:
        import capo_iot_events.types.detector_model_definition

        out["detector_model_definition"] = (
            capo_iot_events.types.detector_model_definition._deserialize_json(
                data["detectorModelDefinition"]
            )
        )
    if data.get("detectorModelConfiguration") is not None:
        import capo_iot_events.types.detector_model_configuration

        out["detector_model_configuration"] = (
            capo_iot_events.types.detector_model_configuration._deserialize_json(
                data["detectorModelConfiguration"]
            )
        )
    return out
