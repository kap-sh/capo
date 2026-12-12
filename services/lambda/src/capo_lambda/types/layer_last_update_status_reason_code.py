"""Generated from Smithy shape ``com.amazonaws.lambda#LayerLastUpdateStatusReasonCode``."""

from typing import Literal, TypeAlias, cast

LayerLastUpdateStatusReasonCode: TypeAlias = Literal["InternalError",]


# --- restJson1 ser/de ---
def serialize_json(value: LayerLastUpdateStatusReasonCode) -> str:
    return value


def deserialize_json(data: str) -> LayerLastUpdateStatusReasonCode:
    return cast(LayerLastUpdateStatusReasonCode, data)
