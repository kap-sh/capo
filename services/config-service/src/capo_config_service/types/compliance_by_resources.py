"""Generated from Smithy shape ``com.amazonaws.configservice#ComplianceByResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.compliance_by_resource

ComplianceByResources: TypeAlias = list[
    "capo_config_service.types.compliance_by_resource.ComplianceByResource"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ComplianceByResources:
    import capo_config_service.types.compliance_by_resource

    out: ComplianceByResources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.compliance_by_resource._deserialize_aws_json_1_1(
                item
            )
        )
    return out
