"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourcesTrendsStringField``."""

from typing import Literal, TypeAlias

ResourcesTrendsStringField: TypeAlias = Literal[
    "account_id",
    "region",
    "resource_type",
    "resource_category",
    "resource_cloud_provider",
    "resource_region",
    "resource_owner_id",
    "resource_owner_organization_id",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourcesTrendsStringField) -> str:
    return value
