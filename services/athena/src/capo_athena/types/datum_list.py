"""Generated from Smithy shape ``com.amazonaws.athena#datumList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.datum

datumList: TypeAlias = list["capo_athena.types.datum.Datum"]


# --- restJson1 ser/de ---
def serialize_json(value: datumList) -> list:
    import capo_athena.types.datum

    out: list = []
    for item in value:
        out.append(capo_athena.types.datum.serialize_json(item))
    return out


def deserialize_json(data: list) -> datumList:
    import capo_athena.types.datum

    out: datumList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.datum.deserialize_json(item))
    return out
