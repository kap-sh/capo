"""Generated from Smithy shape ``com.amazonaws.connectcases#FieldIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.field_identifier

FieldIdentifierList: TypeAlias = list[
    "capo_connectcases.types.field_identifier.FieldIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldIdentifierList) -> list:
    import capo_connectcases.types.field_identifier

    out: list = []
    for item in value:
        out.append(capo_connectcases.types.field_identifier._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FieldIdentifierList:
    import capo_connectcases.types.field_identifier

    out: FieldIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.field_identifier._deserialize_json(item))
    return out
