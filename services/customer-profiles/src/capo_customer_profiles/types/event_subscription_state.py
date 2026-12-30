"""Generated from Smithy shape ``com.amazonaws.customerprofiles#EventSubscriptionState``."""

from typing import Literal, TypeAlias, cast

EventSubscriptionState: TypeAlias = Literal[
    "RUNNING",
    "UNHEALTHY",
    "STOPPED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> EventSubscriptionState:
    return cast(EventSubscriptionState, data)
