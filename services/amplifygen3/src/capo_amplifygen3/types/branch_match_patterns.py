"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BranchMatchPatterns``."""

from typing import TypeAlias

BranchMatchPatterns: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: BranchMatchPatterns) -> list:
    return list(value)


def _deserialize_json(data: list) -> BranchMatchPatterns:
    return [item for item in data if item is not None]
