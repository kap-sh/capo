"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#ParticipantTokenCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.participant_token_capability

ParticipantTokenCapabilities: TypeAlias = list[
    "capo_ivs_realtime.types.participant_token_capability.ParticipantTokenCapability"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ParticipantTokenCapabilities) -> list:
    return list(value)


def _deserialize_json(data: list) -> ParticipantTokenCapabilities:
    return [item for item in data if item is not None]
