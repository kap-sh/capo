"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#Participants``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.participant

Participants: TypeAlias = list["capo_chime_sdk_voice.types.participant.Participant"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Participants:
    import capo_chime_sdk_voice.types.participant

    out: Participants = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime_sdk_voice.types.participant._deserialize_json(item))
    return out


def _redact_sensitive(value: Participants) -> list[Any]:
    import capo_chime_sdk_voice.types.participant

    return [
        capo_chime_sdk_voice.types.participant._redact_sensitive(item) for item in value
    ]
