"""Generated from Smithy shape ``com.amazonaws.connectcases#FieldValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.field_value

FieldValueList: TypeAlias = list["capo_connectcases.types.field_value.FieldValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldValueList) -> list:
    import capo_connectcases.types.field_value

    out: list = []
    for item in value:
        out.append(capo_connectcases.types.field_value._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FieldValueList:
    import capo_connectcases.types.field_value

    out: FieldValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.field_value._deserialize_json(item))
    return out
