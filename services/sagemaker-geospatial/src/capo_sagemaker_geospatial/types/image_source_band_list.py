"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#ImageSourceBandList``."""

from typing import TypeAlias

ImageSourceBandList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImageSourceBandList:
    return [item for item in data if item is not None]
