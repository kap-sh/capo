"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutVoiceConnectorEmergencyCallingConfigurationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.emergency_calling_configuration
    import capo_chime_sdk_voice.types.voice_connector_id


class PutVoiceConnectorEmergencyCallingConfigurationRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""
    emergency_calling_configuration: "capo_chime_sdk_voice.types.emergency_calling_configuration.EmergencyCallingConfiguration"
    """<p>The configuration being updated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: PutVoiceConnectorEmergencyCallingConfigurationRequest,
) -> dict:
    out: dict = {}
    import capo_chime_sdk_voice.types.emergency_calling_configuration

    out["EmergencyCallingConfiguration"] = (
        capo_chime_sdk_voice.types.emergency_calling_configuration._serialize_json(
            value["emergency_calling_configuration"]
        )
    )
    return out


def _redact_sensitive(
    value: PutVoiceConnectorEmergencyCallingConfigurationRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "emergency_calling_configuration" in value:
        import capo_chime_sdk_voice.types.emergency_calling_configuration

        out["emergency_calling_configuration"] = (
            capo_chime_sdk_voice.types.emergency_calling_configuration._redact_sensitive(
                value["emergency_calling_configuration"]
            )
        )
    return out
