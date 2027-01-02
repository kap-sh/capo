"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourceGroupByField``."""

from typing import Literal, TypeAlias

ResourceGroupByField: TypeAlias = Literal[
    "AccountId",
    "AccountName",
    "Region",
    "ResourceProvider",
    "ResourceOwnerAccountId",
    "ResourceOwnerOrgId",
    "ResourceCloudPartition",
    "ResourceRegion",
    "ResourceCategory",
    "ResourceType",
    "ResourceName",
    "FindingsSummary.FindingType",
    "ResourceSubCategory",
    "DiscoveryType",
    "ResourceInfo.AIDetails.HostResourceType",
    "ResourceInfo.AIDetails.CanonicalId",
    "ResourceCriticality",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceGroupByField) -> str:
    return value
