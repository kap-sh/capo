"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#StreamErrorCode``."""

from typing import Literal, TypeAlias, cast

"""The error codes a ModelStreamError can carry."""
StreamErrorCode: TypeAlias = Literal[
    "StreamBroken",
    "ModelInvocationTimeExceeded",
]


# --- restJson1 ser/de ---
def serialize_json(value: StreamErrorCode) -> str:
    return value


def deserialize_json(data: str) -> StreamErrorCode:
    return cast(StreamErrorCode, data)
