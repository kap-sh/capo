"""Generated from Smithy shape ``com.amazonaws.athena#RowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.row

RowList: TypeAlias = list["capo_athena.types.row.Row"]


# --- restJson1 ser/de ---
def serialize_json(value: RowList) -> list:
    import capo_athena.types.row

    out: list = []
    for item in value:
        out.append(capo_athena.types.row.serialize_json(item))
    return out


def deserialize_json(data: list) -> RowList:
    import capo_athena.types.row

    out: RowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.row.deserialize_json(item))
    return out
