"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchDeleteClusterNodeLogicalIdsErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_delete_cluster_node_logical_ids_error

BatchDeleteClusterNodeLogicalIdsErrorList: TypeAlias = list[
    "capo_sagemaker.types.batch_delete_cluster_node_logical_ids_error.BatchDeleteClusterNodeLogicalIdsError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchDeleteClusterNodeLogicalIdsErrorList:
    import capo_sagemaker.types.batch_delete_cluster_node_logical_ids_error

    out: BatchDeleteClusterNodeLogicalIdsErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.batch_delete_cluster_node_logical_ids_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
