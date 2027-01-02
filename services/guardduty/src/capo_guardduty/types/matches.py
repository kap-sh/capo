"""Generated from Smithy shape ``com.amazonaws.guardduty#Matches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.match

Matches: TypeAlias = list["capo_guardduty.types.match.Match"]


# --- restJson1 ser/de ---
def _serialize_json(value: Matches) -> list:
    return list(value)


def _deserialize_json(data: list) -> Matches:
    return [item for item in data if item is not None]
