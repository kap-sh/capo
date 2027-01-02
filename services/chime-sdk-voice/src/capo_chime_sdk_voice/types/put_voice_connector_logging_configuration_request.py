"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutVoiceConnectorLoggingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.logging_configuration
    import capo_chime_sdk_voice.types.voice_connector_id


class PutVoiceConnectorLoggingConfigurationRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""
    logging_configuration: (
        "capo_chime_sdk_voice.types.logging_configuration.LoggingConfiguration"
    )
    """<p>The logging configuration being updated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutVoiceConnectorLoggingConfigurationRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_voice.types.logging_configuration

    out["LoggingConfiguration"] = (
        capo_chime_sdk_voice.types.logging_configuration._serialize_json(
            value["logging_configuration"]
        )
    )
    return out
