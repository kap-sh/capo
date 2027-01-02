"""Generated from Smithy shape ``com.amazonaws.eks#EksAnywhereSubscriptionStatus``."""

from typing import Literal, TypeAlias

EksAnywhereSubscriptionStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "UPDATING",
    "EXPIRING",
    "EXPIRED",
    "DELETING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EksAnywhereSubscriptionStatus) -> str:
    return value
