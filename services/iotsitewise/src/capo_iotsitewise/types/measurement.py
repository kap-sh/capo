"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Measurement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.measurement_processing_config


class Measurement(TypedDict, closed=True):
    processing_config: NotRequired[
        "capo_iotsitewise.types.measurement_processing_config.MeasurementProcessingConfig"
    ]
    """<p>The processing configuration for the given measurement property. You can configure measurements to be kept at the edge or forwarded to the Amazon Web Services Cloud. By default, measurements are forwarded to the cloud.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Measurement) -> dict:
    out: dict = {}
    if "processing_config" in value:
        import capo_iotsitewise.types.measurement_processing_config

        out["processingConfig"] = (
            capo_iotsitewise.types.measurement_processing_config._serialize_json(
                value["processing_config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Measurement:
    out: Measurement = {}  # type: ignore[typeddict-item]
    if data.get("processingConfig") is not None:
        import capo_iotsitewise.types.measurement_processing_config

        out["processing_config"] = (
            capo_iotsitewise.types.measurement_processing_config._deserialize_json(
                data["processingConfig"]
            )
        )
    return out
