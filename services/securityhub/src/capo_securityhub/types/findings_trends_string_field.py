"""Generated from Smithy shape ``com.amazonaws.securityhub#FindingsTrendsStringField``."""

from typing import Literal, TypeAlias

FindingsTrendsStringField: TypeAlias = Literal[
    "account_id",
    "region",
    "finding_types",
    "finding_status",
    "finding_cve_ids",
    "finding_compliance_status",
    "finding_control_id",
    "finding_class_name",
    "finding_provider",
    "finding_activity_name",
    "resource_cloud_providers",
    "resource_regions",
    "resource_owner_ids",
    "resource_owner_organization_ids",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FindingsTrendsStringField) -> str:
    return value
