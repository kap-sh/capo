"""Generated from Smithy shape ``com.amazonaws.sagemaker#DesiredWeightAndCapacityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.desired_weight_and_capacity

DesiredWeightAndCapacityList: TypeAlias = list[
    "capo_sagemaker.types.desired_weight_and_capacity.DesiredWeightAndCapacity"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DesiredWeightAndCapacityList) -> list:
    import capo_sagemaker.types.desired_weight_and_capacity

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.desired_weight_and_capacity._serialize_aws_json_1_1(
                item
            )
        )
    return out
