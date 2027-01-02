"""Generated from Smithy shape ``com.amazonaws.batch#PlatformCapability``."""

from typing import Literal, TypeAlias, cast

PlatformCapability: TypeAlias = Literal[
    "EC2",
    "FARGATE",
    "MANAGED_INSTANCES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PlatformCapability) -> str:
    return value


def _deserialize_json(data: str) -> PlatformCapability:
    return cast(PlatformCapability, data)
