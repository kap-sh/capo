"""Generated from Smithy shape ``com.amazonaws.quicksight#RefreshFailureAlertStatus``."""

from typing import Literal, TypeAlias, cast

RefreshFailureAlertStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RefreshFailureAlertStatus) -> str:
    return value


def _deserialize_json(data: str) -> RefreshFailureAlertStatus:
    return cast(RefreshFailureAlertStatus, data)
