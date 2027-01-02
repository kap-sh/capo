"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ExternalIdProperty``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.string

ExternalIdProperty: TypeAlias = dict[
    "capo_iottwinmaker.types.string.String", "capo_iottwinmaker.types.string.String"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ExternalIdProperty) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ExternalIdProperty:
    out: ExternalIdProperty = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
