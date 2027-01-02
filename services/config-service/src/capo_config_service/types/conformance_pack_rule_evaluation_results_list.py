"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackRuleEvaluationResultsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_evaluation_result

ConformancePackRuleEvaluationResultsList: TypeAlias = list[
    "capo_config_service.types.conformance_pack_evaluation_result.ConformancePackEvaluationResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConformancePackRuleEvaluationResultsList:
    import capo_config_service.types.conformance_pack_evaluation_result

    out: ConformancePackRuleEvaluationResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.conformance_pack_evaluation_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
