"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CloudWatchLogsDeliveryStatus``."""

from typing import Literal, TypeAlias, cast

CloudWatchLogsDeliveryStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CloudWatchLogsDeliveryStatus) -> str:
    return value


def _deserialize_json(data: str) -> CloudWatchLogsDeliveryStatus:
    return cast(CloudWatchLogsDeliveryStatus, data)
