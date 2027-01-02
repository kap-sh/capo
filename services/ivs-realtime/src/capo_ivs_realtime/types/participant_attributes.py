"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#ParticipantAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.string

ParticipantAttributes: TypeAlias = dict[
    "capo_ivs_realtime.types.string.String", "capo_ivs_realtime.types.string.String"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ParticipantAttributes) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ParticipantAttributes:
    out: ParticipantAttributes = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
