"""Generated from Smithy shape ``com.amazonaws.sagemaker#MoveClusterNodesErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.move_cluster_nodes_error

MoveClusterNodesErrorList: TypeAlias = list[
    "capo_sagemaker.types.move_cluster_nodes_error.MoveClusterNodesError"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: MoveClusterNodesErrorList) -> list:
    import capo_sagemaker.types.move_cluster_nodes_error

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.move_cluster_nodes_error.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> MoveClusterNodesErrorList:
    import capo_sagemaker.types.move_cluster_nodes_error

    out: MoveClusterNodesErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.move_cluster_nodes_error.deserialize_aws_json_1_1(item)
        )
    return out
