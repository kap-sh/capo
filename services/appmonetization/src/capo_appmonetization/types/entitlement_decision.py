"""Generated from Smithy shape ``com.amazonaws.appmonetization#EntitlementDecision``."""

from typing import Literal, TypeAlias, cast

"""The outcome of an entitlement check."""
EntitlementDecision: TypeAlias = Literal[
    "ALLOW",
    "DENY",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> EntitlementDecision:
    return cast(EntitlementDecision, data)
