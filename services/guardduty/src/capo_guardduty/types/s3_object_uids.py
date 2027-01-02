"""Generated from Smithy shape ``com.amazonaws.guardduty#S3ObjectUids``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

S3ObjectUids: TypeAlias = list["capo_guardduty.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> S3ObjectUids:
    return [item for item in data if item is not None]
