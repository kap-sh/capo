"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchReplaceClusterNodesError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_replace_cluster_nodes_error_code
    import capo_sagemaker.types.cluster_node_id
    import capo_sagemaker.types.string


class BatchReplaceClusterNodesError(TypedDict, closed=True):
    node_id: NotRequired["capo_sagemaker.types.cluster_node_id.ClusterNodeId"]
    """<p>The EC2 instance ID of the node that encountered an error during the replacement operation.</p>"""
    error_code: NotRequired[
        "capo_sagemaker.types.batch_replace_cluster_nodes_error_code.BatchReplaceClusterNodesErrorCode"
    ]
    """<p>The error code associated with the error encountered when replacing a node.</p> <p>Possible values:</p> <ul> <li> <p> <code>InstanceIdNotFound</code>: The instance does not exist in the specified cluster.</p> </li> <li> <p> <code>InvalidInstanceStatus</code>: The instance is in a state that does not allow replacement. Wait for the instance to finish any ongoing changes before retrying.</p> </li> <li> <p> <code>InstanceIdInUse</code>: Another operation is already in progress for this node. Wait for the operation to complete before retrying.</p> </li> <li> <p> <code>InternalServerError</code>: An internal error occurred while processing this node.</p> </li> </ul>"""
    message: NotRequired["capo_sagemaker.types.string.String"]
    """<p>A human-readable message describing the error encountered when replacing a node.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchReplaceClusterNodesError:
    out: BatchReplaceClusterNodesError = {}  # type: ignore[typeddict-item]
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    if data.get("ErrorCode") is not None:
        import capo_sagemaker.types.batch_replace_cluster_nodes_error_code

        out["error_code"] = (
            capo_sagemaker.types.batch_replace_cluster_nodes_error_code._deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
