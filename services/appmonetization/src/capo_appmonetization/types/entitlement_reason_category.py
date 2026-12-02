"""Generated from Smithy shape ``com.amazonaws.appmonetization#EntitlementReasonCategory``."""

from typing import Literal, TypeAlias, cast

"""The category of reason for an entitlement decision."""
EntitlementReasonCategory: TypeAlias = Literal[
    "CAPABILITY",
    "USAGE",
    "SYSTEM",
]


# --- restJson1 ser/de ---
def serialize_json(value: EntitlementReasonCategory) -> str:
    return value


def deserialize_json(data: str) -> EntitlementReasonCategory:
    return cast(EntitlementReasonCategory, data)
