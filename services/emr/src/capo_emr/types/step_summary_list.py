"""Generated from Smithy shape ``com.amazonaws.emr#StepSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.step_summary

StepSummaryList: TypeAlias = list["capo_emr.types.step_summary.StepSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StepSummaryList:
    import capo_emr.types.step_summary

    out: StepSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.step_summary._deserialize_aws_json_1_1(item))
    return out
