"""Generated from Smithy shape ``com.amazonaws.devopsagent#NotificationDeliveryStatus``."""

from typing import Literal, TypeAlias, cast

NotificationDeliveryStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationDeliveryStatus) -> str:
    return value


def _deserialize_json(data: str) -> NotificationDeliveryStatus:
    return cast(NotificationDeliveryStatus, data)
