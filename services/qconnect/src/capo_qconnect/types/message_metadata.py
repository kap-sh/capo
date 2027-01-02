"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.non_empty_string

MessageMetadata: TypeAlias = dict[
    "capo_qconnect.types.non_empty_string.NonEmptyString",
    "capo_qconnect.types.non_empty_string.NonEmptyString",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MessageMetadata) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
