"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchDeleteClusterNodesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_delete_cluster_node_logical_ids_error_list
    import capo_sagemaker.types.batch_delete_cluster_nodes_error_list
    import capo_sagemaker.types.cluster_node_ids
    import capo_sagemaker.types.cluster_node_logical_id_list


class BatchDeleteClusterNodesResponse(TypedDict, closed=True):
    failed: NotRequired[
        "capo_sagemaker.types.batch_delete_cluster_nodes_error_list.BatchDeleteClusterNodesErrorList"
    ]
    """<p>A list of errors encountered when deleting the specified nodes.</p>"""
    successful: NotRequired["capo_sagemaker.types.cluster_node_ids.ClusterNodeIds"]
    """<p>A list of node IDs that were successfully deleted from the specified cluster.</p>"""
    failed_node_logical_ids: NotRequired[
        "capo_sagemaker.types.batch_delete_cluster_node_logical_ids_error_list.BatchDeleteClusterNodeLogicalIdsErrorList"
    ]
    """<p>A list of <code>NodeLogicalIds</code> that could not be deleted, along with error information explaining why the deletion failed.</p>"""
    successful_node_logical_ids: NotRequired[
        "capo_sagemaker.types.cluster_node_logical_id_list.ClusterNodeLogicalIdList"
    ]
    """<p>A list of <code>NodeLogicalIds</code> that were successfully deleted from the cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteClusterNodesResponse:
    out: BatchDeleteClusterNodesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Failed") is not None:
        import capo_sagemaker.types.batch_delete_cluster_nodes_error_list

        out["failed"] = (
            capo_sagemaker.types.batch_delete_cluster_nodes_error_list._deserialize_aws_json_1_1(
                data["Failed"]
            )
        )
    if data.get("Successful") is not None:
        import capo_sagemaker.types.cluster_node_ids

        out["successful"] = (
            capo_sagemaker.types.cluster_node_ids._deserialize_aws_json_1_1(
                data["Successful"]
            )
        )
    if data.get("FailedNodeLogicalIds") is not None:
        import capo_sagemaker.types.batch_delete_cluster_node_logical_ids_error_list

        out["failed_node_logical_ids"] = (
            capo_sagemaker.types.batch_delete_cluster_node_logical_ids_error_list._deserialize_aws_json_1_1(
                data["FailedNodeLogicalIds"]
            )
        )
    if data.get("SuccessfulNodeLogicalIds") is not None:
        import capo_sagemaker.types.cluster_node_logical_id_list

        out["successful_node_logical_ids"] = (
            capo_sagemaker.types.cluster_node_logical_id_list._deserialize_aws_json_1_1(
                data["SuccessfulNodeLogicalIds"]
            )
        )
    return out
