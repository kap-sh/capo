"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Metadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.metadata_key
    import capo_iotsitewise.types.metadata_value

Metadata: TypeAlias = dict[
    "capo_iotsitewise.types.metadata_key.MetadataKey",
    "capo_iotsitewise.types.metadata_value.MetadataValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: Metadata) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> Metadata:
    out: Metadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
