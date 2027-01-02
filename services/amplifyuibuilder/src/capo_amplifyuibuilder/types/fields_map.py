"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#FieldsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.field_config

FieldsMap: TypeAlias = dict[
    "str", "capo_amplifyuibuilder.types.field_config.FieldConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: FieldsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_amplifyuibuilder.types.field_config

        out[key] = capo_amplifyuibuilder.types.field_config._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> FieldsMap:
    out: FieldsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_amplifyuibuilder.types.field_config

        out[key] = capo_amplifyuibuilder.types.field_config._deserialize_json(value)
    return out
