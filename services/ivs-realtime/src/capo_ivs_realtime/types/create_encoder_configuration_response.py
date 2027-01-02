"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#CreateEncoderConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.encoder_configuration


class CreateEncoderConfigurationResponse(TypedDict, closed=True):
    encoder_configuration: NotRequired[
        "capo_ivs_realtime.types.encoder_configuration.EncoderConfiguration"
    ]
    """<p>The EncoderConfiguration that was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateEncoderConfigurationResponse:
    out: CreateEncoderConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("encoderConfiguration") is not None:
        import capo_ivs_realtime.types.encoder_configuration

        out["encoder_configuration"] = (
            capo_ivs_realtime.types.encoder_configuration._deserialize_json(
                data["encoderConfiguration"]
            )
        )
    return out
