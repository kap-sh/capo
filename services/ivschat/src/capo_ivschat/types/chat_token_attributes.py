"""Generated from Smithy shape ``com.amazonaws.ivschat#ChatTokenAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivschat.types.string

ChatTokenAttributes: TypeAlias = dict[
    "capo_ivschat.types.string.String", "capo_ivschat.types.string.String"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ChatTokenAttributes) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
