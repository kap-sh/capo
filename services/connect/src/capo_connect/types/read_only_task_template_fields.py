"""Generated from Smithy shape ``com.amazonaws.connect#ReadOnlyTaskTemplateFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.read_only_field_info

ReadOnlyTaskTemplateFields: TypeAlias = list[
    "capo_connect.types.read_only_field_info.ReadOnlyFieldInfo"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReadOnlyTaskTemplateFields) -> list:
    import capo_connect.types.read_only_field_info

    out: list = []
    for item in value:
        out.append(capo_connect.types.read_only_field_info._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ReadOnlyTaskTemplateFields:
    import capo_connect.types.read_only_field_info

    out: ReadOnlyTaskTemplateFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.read_only_field_info._deserialize_json(item))
    return out
