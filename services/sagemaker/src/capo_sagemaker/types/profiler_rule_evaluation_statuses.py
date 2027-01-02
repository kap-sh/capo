"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProfilerRuleEvaluationStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.profiler_rule_evaluation_status

ProfilerRuleEvaluationStatuses: TypeAlias = list[
    "capo_sagemaker.types.profiler_rule_evaluation_status.ProfilerRuleEvaluationStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProfilerRuleEvaluationStatuses:
    import capo_sagemaker.types.profiler_rule_evaluation_status

    out: ProfilerRuleEvaluationStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.profiler_rule_evaluation_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
