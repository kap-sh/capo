"""Generated from Smithy shape ``com.amazonaws.guardduty#NotMatches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.not_match

NotMatches: TypeAlias = list["capo_guardduty.types.not_match.NotMatch"]


# --- restJson1 ser/de ---
def _serialize_json(value: NotMatches) -> list:
    return list(value)


def _deserialize_json(data: list) -> NotMatches:
    return [item for item in data if item is not None]
