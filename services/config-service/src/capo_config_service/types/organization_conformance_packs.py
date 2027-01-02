"""Generated from Smithy shape ``com.amazonaws.configservice#OrganizationConformancePacks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.organization_conformance_pack

OrganizationConformancePacks: TypeAlias = list[
    "capo_config_service.types.organization_conformance_pack.OrganizationConformancePack"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrganizationConformancePacks:
    import capo_config_service.types.organization_conformance_pack

    out: OrganizationConformancePacks = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.organization_conformance_pack._deserialize_aws_json_1_1(
                item
            )
        )
    return out
