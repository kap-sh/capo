"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateEvaluationResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_evaluation_result

AggregateEvaluationResultList: TypeAlias = list[
    "capo_config_service.types.aggregate_evaluation_result.AggregateEvaluationResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AggregateEvaluationResultList:
    import capo_config_service.types.aggregate_evaluation_result

    out: AggregateEvaluationResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.aggregate_evaluation_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
