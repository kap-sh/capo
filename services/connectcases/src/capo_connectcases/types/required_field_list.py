"""Generated from Smithy shape ``com.amazonaws.connectcases#RequiredFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.required_field

RequiredFieldList: TypeAlias = list[
    "capo_connectcases.types.required_field.RequiredField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RequiredFieldList) -> list:
    import capo_connectcases.types.required_field

    out: list = []
    for item in value:
        out.append(capo_connectcases.types.required_field._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RequiredFieldList:
    import capo_connectcases.types.required_field

    out: RequiredFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.required_field._deserialize_json(item))
    return out
