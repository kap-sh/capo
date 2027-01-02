"""Generated from Smithy shape ``com.amazonaws.guardduty#FindingIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.finding_id

FindingIds: TypeAlias = list["capo_guardduty.types.finding_id.FindingId"]


# --- restJson1 ser/de ---
def _serialize_json(value: FindingIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> FindingIds:
    return [item for item in data if item is not None]
