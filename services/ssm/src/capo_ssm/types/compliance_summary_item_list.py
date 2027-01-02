"""Generated from Smithy shape ``com.amazonaws.ssm#ComplianceSummaryItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.compliance_summary_item

ComplianceSummaryItemList: TypeAlias = list[
    "capo_ssm.types.compliance_summary_item.ComplianceSummaryItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ComplianceSummaryItemList:
    import capo_ssm.types.compliance_summary_item

    out: ComplianceSummaryItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.compliance_summary_item._deserialize_aws_json_1_1(item)
        )
    return out
