"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#DNISEmergencyCallingConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.dnis_emergency_calling_configuration

DNISEmergencyCallingConfigurationList: TypeAlias = list[
    "capo_chime_sdk_voice.types.dnis_emergency_calling_configuration.DNISEmergencyCallingConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DNISEmergencyCallingConfigurationList) -> list:
    import capo_chime_sdk_voice.types.dnis_emergency_calling_configuration

    out: list = []
    for item in value:
        out.append(
            capo_chime_sdk_voice.types.dnis_emergency_calling_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> DNISEmergencyCallingConfigurationList:
    import capo_chime_sdk_voice.types.dnis_emergency_calling_configuration

    out: DNISEmergencyCallingConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_voice.types.dnis_emergency_calling_configuration._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: DNISEmergencyCallingConfigurationList) -> list[Any]:
    import capo_chime_sdk_voice.types.dnis_emergency_calling_configuration

    return [
        capo_chime_sdk_voice.types.dnis_emergency_calling_configuration._redact_sensitive(
            item
        )
        for item in value
    ]
