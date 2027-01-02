"""Generated from Smithy shape ``com.amazonaws.connect#NotificationType``."""

from typing import Literal, TypeAlias

NotificationType: TypeAlias = Literal[
    "WIDGET_VIEW",
    "WIDGET_ACTION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationType) -> str:
    return value
