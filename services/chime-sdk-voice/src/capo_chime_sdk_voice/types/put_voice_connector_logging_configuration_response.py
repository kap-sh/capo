"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutVoiceConnectorLoggingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.logging_configuration


class PutVoiceConnectorLoggingConfigurationResponse(TypedDict, closed=True):
    logging_configuration: NotRequired[
        "capo_chime_sdk_voice.types.logging_configuration.LoggingConfiguration"
    ]
    """<p>The updated logging configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutVoiceConnectorLoggingConfigurationResponse:
    out: PutVoiceConnectorLoggingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("LoggingConfiguration") is not None:
        import capo_chime_sdk_voice.types.logging_configuration

        out["logging_configuration"] = (
            capo_chime_sdk_voice.types.logging_configuration._deserialize_json(
                data["LoggingConfiguration"]
            )
        )
    return out
