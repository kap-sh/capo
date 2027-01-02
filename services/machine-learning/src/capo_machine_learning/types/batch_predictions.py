"""Generated from Smithy shape ``com.amazonaws.machinelearning#BatchPredictions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_machine_learning.types.batch_prediction

BatchPredictions: TypeAlias = list[
    "capo_machine_learning.types.batch_prediction.BatchPrediction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchPredictions:
    import capo_machine_learning.types.batch_prediction

    out: BatchPredictions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_machine_learning.types.batch_prediction._deserialize_aws_json_1_1(item)
        )
    return out
