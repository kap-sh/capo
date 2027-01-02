"""Generated from Smithy shape ``com.amazonaws.qbusiness#UserGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.string

UserGroups: TypeAlias = list["capo_qbusiness.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: UserGroups) -> list:
    return list(value)


def _deserialize_json(data: list) -> UserGroups:
    return [item for item in data if item is not None]
