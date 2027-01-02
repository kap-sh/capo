"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchReplaceClusterNodesErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_replace_cluster_nodes_error

BatchReplaceClusterNodesErrors: TypeAlias = list[
    "capo_sagemaker.types.batch_replace_cluster_nodes_error.BatchReplaceClusterNodesError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchReplaceClusterNodesErrors:
    import capo_sagemaker.types.batch_replace_cluster_nodes_error

    out: BatchReplaceClusterNodesErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.batch_replace_cluster_nodes_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
