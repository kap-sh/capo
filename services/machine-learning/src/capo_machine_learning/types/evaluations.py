"""Generated from Smithy shape ``com.amazonaws.machinelearning#Evaluations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_machine_learning.types.evaluation

Evaluations: TypeAlias = list["capo_machine_learning.types.evaluation.Evaluation"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Evaluations:
    import capo_machine_learning.types.evaluation

    out: Evaluations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_machine_learning.types.evaluation._deserialize_aws_json_1_1(item)
        )
    return out
