"""Generated from Smithy shape ``com.amazonaws.amplifygen3#S3DeliveryStatus``."""

from typing import Literal, TypeAlias, cast

S3DeliveryStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: S3DeliveryStatus) -> str:
    return value


def _deserialize_json(data: str) -> S3DeliveryStatus:
    return cast(S3DeliveryStatus, data)
