"""Generated from Smithy shape ``com.amazonaws.datazone#SubscriptionStatus``."""

from typing import Literal, TypeAlias, cast

SubscriptionStatus: TypeAlias = Literal[
    "APPROVED",
    "REVOKED",
    "CANCELLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubscriptionStatus) -> str:
    return value


def _deserialize_json(data: str) -> SubscriptionStatus:
    return cast(SubscriptionStatus, data)
