"""Generated from Smithy shape ``com.amazonaws.machinelearning#MLModels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_machine_learning.types.ml_model

MLModels: TypeAlias = list["capo_machine_learning.types.ml_model.MLModel"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MLModels:
    import capo_machine_learning.types.ml_model

    out: MLModels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_machine_learning.types.ml_model._deserialize_aws_json_1_1(item))
    return out
