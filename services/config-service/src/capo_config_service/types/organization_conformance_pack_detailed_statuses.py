"""Generated from Smithy shape ``com.amazonaws.configservice#OrganizationConformancePackDetailedStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.organization_conformance_pack_detailed_status

OrganizationConformancePackDetailedStatuses: TypeAlias = list[
    "capo_config_service.types.organization_conformance_pack_detailed_status.OrganizationConformancePackDetailedStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> OrganizationConformancePackDetailedStatuses:
    import capo_config_service.types.organization_conformance_pack_detailed_status

    out: OrganizationConformancePackDetailedStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.organization_conformance_pack_detailed_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
