"""Generated from Smithy shape ``com.amazonaws.athena#SupportedDPUSizeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.integer

SupportedDPUSizeList: TypeAlias = list["capo_athena.types.integer.Integer"]


# --- restJson1 ser/de ---
def serialize_json(value: SupportedDPUSizeList) -> list:
    return list(value)


def deserialize_json(data: list) -> SupportedDPUSizeList:
    return [item for item in data if item is not None]
