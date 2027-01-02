"""Generated from Smithy shape ``com.amazonaws.inspector2#LambdaLayerList``."""

from typing import TypeAlias

LambdaLayerList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LambdaLayerList:
    return [item for item in data if item is not None]
