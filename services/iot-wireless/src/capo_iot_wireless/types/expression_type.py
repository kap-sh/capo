"""Generated from Smithy shape ``com.amazonaws.iotwireless#ExpressionType``."""

from typing import Literal, TypeAlias, cast

ExpressionType: TypeAlias = Literal[
    "RuleName",
    "MqttTopic",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExpressionType) -> str:
    return value


def _deserialize_json(data: str) -> ExpressionType:
    return cast(ExpressionType, data)
