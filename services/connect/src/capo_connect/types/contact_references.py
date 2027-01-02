"""Generated from Smithy shape ``com.amazonaws.connect#ContactReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.reference
    import capo_connect.types.reference_key

ContactReferences: TypeAlias = dict[
    "capo_connect.types.reference_key.ReferenceKey",
    "capo_connect.types.reference.Reference",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ContactReferences) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_connect.types.reference

        out[key] = capo_connect.types.reference._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> ContactReferences:
    out: ContactReferences = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_connect.types.reference

        out[key] = capo_connect.types.reference._deserialize_json(value)
    return out
