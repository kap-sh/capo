"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DatabaseS3DeliveryStatus``."""

from typing import Literal, TypeAlias, cast

DatabaseS3DeliveryStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DatabaseS3DeliveryStatus) -> str:
    return value


def _deserialize_json(data: str) -> DatabaseS3DeliveryStatus:
    return cast(DatabaseS3DeliveryStatus, data)
