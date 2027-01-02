"""Generated from Smithy shape ``com.amazonaws.configservice#ComplianceSummariesByResourceType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.compliance_summary_by_resource_type

ComplianceSummariesByResourceType: TypeAlias = list[
    "capo_config_service.types.compliance_summary_by_resource_type.ComplianceSummaryByResourceType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ComplianceSummariesByResourceType:
    import capo_config_service.types.compliance_summary_by_resource_type

    out: ComplianceSummariesByResourceType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.compliance_summary_by_resource_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
