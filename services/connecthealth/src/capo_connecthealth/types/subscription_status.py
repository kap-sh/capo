"""Generated from Smithy shape ``com.amazonaws.connecthealth#SubscriptionStatus``."""

from typing import Literal, TypeAlias, cast

SubscriptionStatus: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
    "DELETED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> SubscriptionStatus:
    return cast(SubscriptionStatus, data)
