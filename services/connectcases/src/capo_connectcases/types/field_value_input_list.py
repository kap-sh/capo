"""Generated from Smithy shape ``com.amazonaws.connectcases#FieldValueInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.field_value_input

FieldValueInputList: TypeAlias = list[
    "capo_connectcases.types.field_value_input.FieldValueInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldValueInputList) -> list:
    import capo_connectcases.types.field_value_input

    out: list = []
    for item in value:
        out.append(capo_connectcases.types.field_value_input._serialize_json(item))
    return out
