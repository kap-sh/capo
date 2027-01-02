"""Generated from Smithy shape ``com.amazonaws.securityhub#RemediationStringField``."""

from typing import Literal, TypeAlias

RemediationStringField: TypeAlias = Literal[
    "Resource.Type",
    "Priority",
    "Status",
    "Resource.Id",
    "Resource.ResourceOwnerAccountId",
    "Resource.CloudProvider",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RemediationStringField) -> str:
    return value
