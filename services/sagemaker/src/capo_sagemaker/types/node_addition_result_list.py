"""Generated from Smithy shape ``com.amazonaws.sagemaker#NodeAdditionResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.node_addition_result

NodeAdditionResultList: TypeAlias = list[
    "capo_sagemaker.types.node_addition_result.NodeAdditionResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NodeAdditionResultList:
    import capo_sagemaker.types.node_addition_result

    out: NodeAdditionResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.node_addition_result._deserialize_aws_json_1_1(item)
        )
    return out
