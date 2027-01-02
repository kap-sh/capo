"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafS3DeliveryStatus``."""

from typing import Literal, TypeAlias, cast

WafS3DeliveryStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WafS3DeliveryStatus) -> str:
    return value


def _deserialize_json(data: str) -> WafS3DeliveryStatus:
    return cast(WafS3DeliveryStatus, data)
