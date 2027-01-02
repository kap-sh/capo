"""Generated from Smithy shape ``com.amazonaws.outposts#SubscriptionStatus``."""

from typing import Literal, TypeAlias, cast

SubscriptionStatus: TypeAlias = Literal[
    "ACTIVE",
    "PENDING",
    "INACTIVE",
    "CANCELLED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> SubscriptionStatus:
    return cast(SubscriptionStatus, data)
