"""Generated from Smithy shape ``com.amazonaws.sagemaker#DebugRuleEvaluationStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.debug_rule_evaluation_status

DebugRuleEvaluationStatuses: TypeAlias = list[
    "capo_sagemaker.types.debug_rule_evaluation_status.DebugRuleEvaluationStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DebugRuleEvaluationStatuses:
    import capo_sagemaker.types.debug_rule_evaluation_status

    out: DebugRuleEvaluationStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.debug_rule_evaluation_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
