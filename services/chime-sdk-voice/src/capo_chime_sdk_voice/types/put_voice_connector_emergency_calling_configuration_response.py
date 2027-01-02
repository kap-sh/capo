"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutVoiceConnectorEmergencyCallingConfigurationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.emergency_calling_configuration


class PutVoiceConnectorEmergencyCallingConfigurationResponse(TypedDict, closed=True):
    emergency_calling_configuration: NotRequired[
        "capo_chime_sdk_voice.types.emergency_calling_configuration.EmergencyCallingConfiguration"
    ]
    """<p>The updated configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> PutVoiceConnectorEmergencyCallingConfigurationResponse:
    out: PutVoiceConnectorEmergencyCallingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("EmergencyCallingConfiguration") is not None:
        import capo_chime_sdk_voice.types.emergency_calling_configuration

        out["emergency_calling_configuration"] = (
            capo_chime_sdk_voice.types.emergency_calling_configuration._deserialize_json(
                data["EmergencyCallingConfiguration"]
            )
        )
    return out


def _redact_sensitive(
    value: PutVoiceConnectorEmergencyCallingConfigurationResponse,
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
