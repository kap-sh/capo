"""Generated from Smithy shape ``com.amazonaws.frauddetector#BatchPredictionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.batch_prediction

BatchPredictionList: TypeAlias = list[
    "capo_frauddetector.types.batch_prediction.BatchPrediction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchPredictionList:
    import capo_frauddetector.types.batch_prediction

    out: BatchPredictionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.batch_prediction._deserialize_aws_json_1_1(item)
        )
    return out
