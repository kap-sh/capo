"""Generated from Smithy shape ``com.amazonaws.connect#RequiredTaskTemplateFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.required_field_info

RequiredTaskTemplateFields: TypeAlias = list[
    "capo_connect.types.required_field_info.RequiredFieldInfo"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RequiredTaskTemplateFields) -> list:
    import capo_connect.types.required_field_info

    out: list = []
    for item in value:
        out.append(capo_connect.types.required_field_info._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RequiredTaskTemplateFields:
    import capo_connect.types.required_field_info

    out: RequiredTaskTemplateFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.required_field_info._deserialize_json(item))
    return out
