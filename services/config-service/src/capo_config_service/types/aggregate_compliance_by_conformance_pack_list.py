"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateComplianceByConformancePackList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_compliance_by_conformance_pack

AggregateComplianceByConformancePackList: TypeAlias = list[
    "capo_config_service.types.aggregate_compliance_by_conformance_pack.AggregateComplianceByConformancePack"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AggregateComplianceByConformancePackList:
    import capo_config_service.types.aggregate_compliance_by_conformance_pack

    out: AggregateComplianceByConformancePackList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.aggregate_compliance_by_conformance_pack._deserialize_aws_json_1_1(
                item
            )
        )
    return out
