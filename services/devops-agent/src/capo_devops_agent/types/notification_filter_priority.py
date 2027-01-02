"""Generated from Smithy shape ``com.amazonaws.devopsagent#NotificationFilterPriority``."""

from typing import Literal, TypeAlias, cast

NotificationFilterPriority: TypeAlias = Literal[
    "CRITICAL",
    "HIGH",
    "MEDIUM",
    "LOW",
    "MINIMAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationFilterPriority) -> str:
    return value


def _deserialize_json(data: str) -> NotificationFilterPriority:
    return cast(NotificationFilterPriority, data)
