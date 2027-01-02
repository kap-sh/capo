"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#SMACreateCallArgumentsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.sensitive_string

SMACreateCallArgumentsMap: TypeAlias = dict[
    "capo_chime_sdk_voice.types.sensitive_string.SensitiveString",
    "capo_chime_sdk_voice.types.sensitive_string.SensitiveString",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SMACreateCallArgumentsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
