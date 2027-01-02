"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateConformancePackComplianceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_conformance_pack_compliance_summary

AggregateConformancePackComplianceSummaryList: TypeAlias = list[
    "capo_config_service.types.aggregate_conformance_pack_compliance_summary.AggregateConformancePackComplianceSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> AggregateConformancePackComplianceSummaryList:
    import capo_config_service.types.aggregate_conformance_pack_compliance_summary

    out: AggregateConformancePackComplianceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.aggregate_conformance_pack_compliance_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
