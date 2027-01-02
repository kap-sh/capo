"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#DetectorTags``."""

from typing import TypeAlias

DetectorTags: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DetectorTags:
    return [item for item in data if item is not None]
