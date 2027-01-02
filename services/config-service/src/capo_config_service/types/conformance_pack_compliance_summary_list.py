"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackComplianceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_compliance_summary

ConformancePackComplianceSummaryList: TypeAlias = list[
    "capo_config_service.types.conformance_pack_compliance_summary.ConformancePackComplianceSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConformancePackComplianceSummaryList:
    import capo_config_service.types.conformance_pack_compliance_summary

    out: ConformancePackComplianceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.conformance_pack_compliance_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
