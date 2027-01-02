"""Generated from Smithy shape ``com.amazonaws.arczonalshift#AutoshiftObserverNotificationStatus``."""

from typing import Literal, TypeAlias, cast

AutoshiftObserverNotificationStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoshiftObserverNotificationStatus) -> str:
    return value


def _deserialize_json(data: str) -> AutoshiftObserverNotificationStatus:
    return cast(AutoshiftObserverNotificationStatus, data)
