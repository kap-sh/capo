"""Generated from Smithy shape ``com.amazonaws.wickr#SecurityGroupStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.generic_string

SecurityGroupStringList: TypeAlias = list[
    "capo_wickr.types.generic_string.GenericString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupStringList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroupStringList:
    return [item for item in data if item is not None]
