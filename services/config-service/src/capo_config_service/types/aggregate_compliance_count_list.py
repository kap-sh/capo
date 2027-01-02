"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateComplianceCountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_compliance_count

AggregateComplianceCountList: TypeAlias = list[
    "capo_config_service.types.aggregate_compliance_count.AggregateComplianceCount"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AggregateComplianceCountList:
    import capo_config_service.types.aggregate_compliance_count

    out: AggregateComplianceCountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.aggregate_compliance_count._deserialize_aws_json_1_1(
                item
            )
        )
    return out
