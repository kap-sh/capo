"""Generated from Smithy shape ``com.amazonaws.appintegrations#ClientAssociationMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.non_blank_string

ClientAssociationMetadata: TypeAlias = dict[
    "capo_appintegrations.types.non_blank_string.NonBlankString",
    "capo_appintegrations.types.non_blank_string.NonBlankString",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ClientAssociationMetadata) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ClientAssociationMetadata:
    out: ClientAssociationMetadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
