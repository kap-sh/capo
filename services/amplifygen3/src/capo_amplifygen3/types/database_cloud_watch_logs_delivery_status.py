"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DatabaseCloudWatchLogsDeliveryStatus``."""

from typing import Literal, TypeAlias, cast

DatabaseCloudWatchLogsDeliveryStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DatabaseCloudWatchLogsDeliveryStatus) -> str:
    return value


def _deserialize_json(data: str) -> DatabaseCloudWatchLogsDeliveryStatus:
    return cast(DatabaseCloudWatchLogsDeliveryStatus, data)
