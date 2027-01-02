"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListOfModelVersionEvaluations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.model_version_evaluation

ListOfModelVersionEvaluations: TypeAlias = list[
    "capo_frauddetector.types.model_version_evaluation.ModelVersionEvaluation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfModelVersionEvaluations:
    import capo_frauddetector.types.model_version_evaluation

    out: ListOfModelVersionEvaluations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.model_version_evaluation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
