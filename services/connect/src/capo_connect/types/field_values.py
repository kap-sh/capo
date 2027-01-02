"""Generated from Smithy shape ``com.amazonaws.connect#FieldValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.field_value

FieldValues: TypeAlias = list["capo_connect.types.field_value.FieldValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldValues) -> list:
    import capo_connect.types.field_value

    out: list = []
    for item in value:
        out.append(capo_connect.types.field_value._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FieldValues:
    import capo_connect.types.field_value

    out: FieldValues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.field_value._deserialize_json(item))
    return out
