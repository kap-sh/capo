"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafCloudWatchLogsDeliveryStatus``."""

from typing import Literal, TypeAlias, cast

WafCloudWatchLogsDeliveryStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WafCloudWatchLogsDeliveryStatus) -> str:
    return value


def _deserialize_json(data: str) -> WafCloudWatchLogsDeliveryStatus:
    return cast(WafCloudWatchLogsDeliveryStatus, data)
