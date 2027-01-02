"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CapabilityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.capability

CapabilityList: TypeAlias = list["capo_chime_sdk_voice.types.capability.Capability"]


# --- restJson1 ser/de ---
def _serialize_json(value: CapabilityList) -> list:
    import capo_chime_sdk_voice.types.capability

    out: list = []
    for item in value:
        out.append(capo_chime_sdk_voice.types.capability._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CapabilityList:
    import capo_chime_sdk_voice.types.capability

    out: CapabilityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime_sdk_voice.types.capability._deserialize_json(item))
    return out
