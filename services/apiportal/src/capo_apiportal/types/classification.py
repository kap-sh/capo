"""Generated from Smithy shape ``com.amazonaws.apiportal#Classification``."""

from typing import Literal, TypeAlias, cast

"""Whether any account has created a ManagedApi for a discovered API, and for a managed API whether it is unused or no longer in the caller's organization. SHADOW - no account has created a ManagedApi for this item. MANAGED - some account in the caller's organization has created a ManagedApi for this item. MANAGED_ZOMBIE - managed and unused: no traffic for at least the account's no-traffic window. The API is still reachable, so this clears once traffic resumes. MANAGED_ORPHANED - managed, but the account hosting the API has left the caller's organization or been closed. The item is a last-known snapshot: it is no longer rediscovered, and its findings are not authorized for the caller. An organizational unit move is not a trigger. MANAGED_ZOMBIE and MANAGED_ORPHANED add detail to a MANAGED item, so neither is returned for an item the caller does not manage, and MANAGED_ORPHANED takes priority over MANAGED_ZOMBIE. Both are derived per request rather than stored, so neither expires on its own."""
Classification: TypeAlias = Literal[
    "SHADOW",
    "MANAGED",
    "MANAGED_ZOMBIE",
    "MANAGED_ORPHANED",
]


# --- restJson1 ser/de ---
def serialize_json(value: Classification) -> str:
    return value


def deserialize_json(data: str) -> Classification:
    return cast(Classification, data)
