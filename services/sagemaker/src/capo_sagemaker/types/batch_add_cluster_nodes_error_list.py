"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchAddClusterNodesErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_add_cluster_nodes_error

BatchAddClusterNodesErrorList: TypeAlias = list[
    "capo_sagemaker.types.batch_add_cluster_nodes_error.BatchAddClusterNodesError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchAddClusterNodesErrorList:
    import capo_sagemaker.types.batch_add_cluster_nodes_error

    out: BatchAddClusterNodesErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.batch_add_cluster_nodes_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
