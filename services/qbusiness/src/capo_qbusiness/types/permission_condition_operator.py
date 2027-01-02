"""Generated from Smithy shape ``com.amazonaws.qbusiness#PermissionConditionOperator``."""

from typing import Literal, TypeAlias

PermissionConditionOperator: TypeAlias = Literal["StringEquals",]


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionConditionOperator) -> str:
    return value
