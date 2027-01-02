"""Generated from Smithy shape ``com.amazonaws.ram#PermissionTypeFilter``."""

from typing import Literal, TypeAlias

PermissionTypeFilter: TypeAlias = Literal[
    "ALL",
    "AWS_MANAGED",
    "CUSTOMER_MANAGED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionTypeFilter) -> str:
    return value
