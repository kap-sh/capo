"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceEvaluations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.resource_evaluation

ResourceEvaluations: TypeAlias = list[
    "capo_config_service.types.resource_evaluation.ResourceEvaluation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceEvaluations:
    import capo_config_service.types.resource_evaluation

    out: ResourceEvaluations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.resource_evaluation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
