"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#ListNotificationRulesFilterName``."""

from typing import Literal, TypeAlias

ListNotificationRulesFilterName: TypeAlias = Literal[
    "EVENT_TYPE_ID",
    "CREATED_BY",
    "RESOURCE",
    "TARGET_ADDRESS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListNotificationRulesFilterName) -> str:
    return value
