"""Generated from Smithy shape ``com.amazonaws.lambda#LayerStateReasonCode``."""

from typing import Literal, TypeAlias, cast

LayerStateReasonCode: TypeAlias = Literal["InternalError",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> LayerStateReasonCode:
    return cast(LayerStateReasonCode, data)
