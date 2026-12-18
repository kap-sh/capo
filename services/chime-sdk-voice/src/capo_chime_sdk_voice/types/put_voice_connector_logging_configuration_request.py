"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutVoiceConnectorLoggingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_chime_sdk_voice.errors import DeserializationError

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
def serialize_json(value: PutVoiceConnectorLoggingConfigurationRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_voice.types.logging_configuration

    out["LoggingConfiguration"] = (
        capo_chime_sdk_voice.types.logging_configuration.serialize_json(
            value["logging_configuration"]
        )
    )
    return out


def deserialize_json(data: dict) -> PutVoiceConnectorLoggingConfigurationRequest:
    out: PutVoiceConnectorLoggingConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorId") is not None:
        out["voice_connector_id"] = data["VoiceConnectorId"]
    else:
        out["voice_connector_id"] = ""
    if data.get("LoggingConfiguration") is not None:
        import capo_chime_sdk_voice.types.logging_configuration

        out["logging_configuration"] = (
            capo_chime_sdk_voice.types.logging_configuration.deserialize_json(
                data["LoggingConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "PutVoiceConnectorLoggingConfigurationRequest.logging_configuration required"
        )
    return out
