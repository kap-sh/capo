"""Generated from Smithy shape ``com.amazonaws.athena#DatabaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.database

DatabaseList: TypeAlias = list["capo_athena.types.database.Database"]


# --- restJson1 ser/de ---
def serialize_json(value: DatabaseList) -> list:
    import capo_athena.types.database

    out: list = []
    for item in value:
        out.append(capo_athena.types.database.serialize_json(item))
    return out


def deserialize_json(data: list) -> DatabaseList:
    import capo_athena.types.database

    out: DatabaseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.database.deserialize_json(item))
    return out
