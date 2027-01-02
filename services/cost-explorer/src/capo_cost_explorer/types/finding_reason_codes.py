"""Generated from Smithy shape ``com.amazonaws.costexplorer#FindingReasonCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.finding_reason_code

FindingReasonCodes: TypeAlias = list[
    "capo_cost_explorer.types.finding_reason_code.FindingReasonCode"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FindingReasonCodes:
    import capo_cost_explorer.types.finding_reason_code

    out: FindingReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.finding_reason_code._deserialize_aws_json_1_1(item)
        )
    return out
