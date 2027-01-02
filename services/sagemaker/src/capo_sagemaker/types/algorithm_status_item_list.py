"""Generated from Smithy shape ``com.amazonaws.sagemaker#AlgorithmStatusItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.algorithm_status_item

AlgorithmStatusItemList: TypeAlias = list[
    "capo_sagemaker.types.algorithm_status_item.AlgorithmStatusItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AlgorithmStatusItemList:
    import capo_sagemaker.types.algorithm_status_item

    out: AlgorithmStatusItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.algorithm_status_item._deserialize_aws_json_1_1(item)
        )
    return out
