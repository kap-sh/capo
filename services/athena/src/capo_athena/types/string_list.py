"""Generated from Smithy shape ``com.amazonaws.athena#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.string

StringList: TypeAlias = list["capo_athena.types.string.String"]


# --- restJson1 ser/de ---
def serialize_json(value: StringList) -> list:
    return list(value)


def deserialize_json(data: list) -> StringList:
    return [item for item in data if item is not None]
