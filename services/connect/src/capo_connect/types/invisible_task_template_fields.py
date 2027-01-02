"""Generated from Smithy shape ``com.amazonaws.connect#InvisibleTaskTemplateFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.invisible_field_info

InvisibleTaskTemplateFields: TypeAlias = list[
    "capo_connect.types.invisible_field_info.InvisibleFieldInfo"
]


# --- restJson1 ser/de ---
def _serialize_json(value: InvisibleTaskTemplateFields) -> list:
    import capo_connect.types.invisible_field_info

    out: list = []
    for item in value:
        out.append(capo_connect.types.invisible_field_info._serialize_json(item))
    return out


def _deserialize_json(data: list) -> InvisibleTaskTemplateFields:
    import capo_connect.types.invisible_field_info

    out: InvisibleTaskTemplateFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.invisible_field_info._deserialize_json(item))
    return out
