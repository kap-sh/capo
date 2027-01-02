"""Generated from Smithy shape ``com.amazonaws.greengrassv2#CoreDeviceStatus``."""

from typing import Literal, TypeAlias, cast

CoreDeviceStatus: TypeAlias = Literal[
    "HEALTHY",
    "UNHEALTHY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CoreDeviceStatus) -> str:
    return value


def _deserialize_json(data: str) -> CoreDeviceStatus:
    return cast(CoreDeviceStatus, data)
