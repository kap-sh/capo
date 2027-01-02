"""Generated from Smithy shape ``com.amazonaws.appintegrations#ObjectConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.fields_map
    import capo_appintegrations.types.non_blank_string

ObjectConfiguration: TypeAlias = dict[
    "capo_appintegrations.types.non_blank_string.NonBlankString",
    "capo_appintegrations.types.fields_map.FieldsMap",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ObjectConfiguration) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_appintegrations.types.fields_map

        out[key] = capo_appintegrations.types.fields_map._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> ObjectConfiguration:
    out: ObjectConfiguration = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_appintegrations.types.fields_map

        out[key] = capo_appintegrations.types.fields_map._deserialize_json(value)
    return out
