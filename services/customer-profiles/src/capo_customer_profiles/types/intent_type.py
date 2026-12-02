"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentType``."""

from typing import Literal, TypeAlias, cast

IntentType: TypeAlias = Literal[
    "PRICE_SENSITIVITY",
    "WEB_SESSION_SUMMARY",
    "UPGRADE_UPSELL_PROPENSITY",
    "LAST_SEARCH_INTENT",
]


# --- restJson1 ser/de ---
def serialize_json(value: IntentType) -> str:
    return value


def deserialize_json(data: str) -> IntentType:
    return cast(IntentType, data)
