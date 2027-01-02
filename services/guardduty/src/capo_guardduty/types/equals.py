"""Generated from Smithy shape ``com.amazonaws.guardduty#Equals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

Equals: TypeAlias = list["capo_guardduty.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: Equals) -> list:
    return list(value)


def _deserialize_json(data: list) -> Equals:
    return [item for item in data if item is not None]
