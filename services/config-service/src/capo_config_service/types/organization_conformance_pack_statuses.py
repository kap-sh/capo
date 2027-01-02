"""Generated from Smithy shape ``com.amazonaws.configservice#OrganizationConformancePackStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.organization_conformance_pack_status

OrganizationConformancePackStatuses: TypeAlias = list[
    "capo_config_service.types.organization_conformance_pack_status.OrganizationConformancePackStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrganizationConformancePackStatuses:
    import capo_config_service.types.organization_conformance_pack_status

    out: OrganizationConformancePackStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.organization_conformance_pack_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
