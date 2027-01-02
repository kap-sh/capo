"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchReplaceClusterNodesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_replace_cluster_node_logical_ids_errors
    import capo_sagemaker.types.batch_replace_cluster_nodes_errors
    import capo_sagemaker.types.cluster_node_ids
    import capo_sagemaker.types.cluster_node_logical_id_list


class BatchReplaceClusterNodesResponse(TypedDict, closed=True):
    successful: NotRequired["capo_sagemaker.types.cluster_node_ids.ClusterNodeIds"]
    """<p>A list of EC2 instance IDs for which the replacement operation was successfully initiated.</p>"""
    failed: NotRequired[
        "capo_sagemaker.types.batch_replace_cluster_nodes_errors.BatchReplaceClusterNodesErrors"
    ]
    """<p>A list of errors encountered for EC2 instance IDs that could not be replaced. Each error includes the instance ID, an error code, and a descriptive message.</p>"""
    failed_node_logical_ids: NotRequired[
        "capo_sagemaker.types.batch_replace_cluster_node_logical_ids_errors.BatchReplaceClusterNodeLogicalIdsErrors"
    ]
    """<p>A list of errors encountered for logical node IDs that could not be replaced. Each error includes the logical node ID, an error code, and a descriptive message. This field is only present when <code>NodeLogicalIds</code> were provided in the request.</p>"""
    successful_node_logical_ids: NotRequired[
        "capo_sagemaker.types.cluster_node_logical_id_list.ClusterNodeLogicalIdList"
    ]
    """<p>A list of logical node IDs for which the replacement operation was successfully initiated. This field is only present when <code>NodeLogicalIds</code> were provided in the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchReplaceClusterNodesResponse:
    out: BatchReplaceClusterNodesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Successful") is not None:
        import capo_sagemaker.types.cluster_node_ids

        out["successful"] = (
            capo_sagemaker.types.cluster_node_ids._deserialize_aws_json_1_1(
                data["Successful"]
            )
        )
    if data.get("Failed") is not None:
        import capo_sagemaker.types.batch_replace_cluster_nodes_errors

        out["failed"] = (
            capo_sagemaker.types.batch_replace_cluster_nodes_errors._deserialize_aws_json_1_1(
                data["Failed"]
            )
        )
    if data.get("FailedNodeLogicalIds") is not None:
        import capo_sagemaker.types.batch_replace_cluster_node_logical_ids_errors

        out["failed_node_logical_ids"] = (
            capo_sagemaker.types.batch_replace_cluster_node_logical_ids_errors._deserialize_aws_json_1_1(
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
