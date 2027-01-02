"""Generated from Smithy shape ``com.amazonaws.frauddetector#ModelPredictionMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.float
    import capo_frauddetector.types.string

ModelPredictionMap: TypeAlias = dict[
    "capo_frauddetector.types.string.string", "capo_frauddetector.types.float.float"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelPredictionMap:
    out: ModelPredictionMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out
