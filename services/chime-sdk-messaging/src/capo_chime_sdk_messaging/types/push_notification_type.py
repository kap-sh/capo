"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#PushNotificationType``."""

from typing import Literal, TypeAlias

PushNotificationType: TypeAlias = Literal[
    "DEFAULT",
    "VOIP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PushNotificationType) -> str:
    return value
