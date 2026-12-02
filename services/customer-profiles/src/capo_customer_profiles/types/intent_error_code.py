"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentErrorCode``."""

from typing import Literal, TypeAlias, cast

"""<p>Error codes for intents that couldn't be generated.</p>"""
IntentErrorCode: TypeAlias = Literal[
    "INSUFFICIENT_DATA",
    "INTENT_NOT_ENABLED",
    "INTERNAL_SERVER_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: IntentErrorCode) -> str:
    return value


def deserialize_json(data: str) -> IntentErrorCode:
    return cast(IntentErrorCode, data)
