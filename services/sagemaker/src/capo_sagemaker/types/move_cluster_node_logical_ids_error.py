"""Generated from Smithy shape ``com.amazonaws.sagemaker#MoveClusterNodeLogicalIdsError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_node_logical_id
    import capo_sagemaker.types.move_cluster_nodes_error_code
    import capo_sagemaker.types.string


class MoveClusterNodeLogicalIdsError(TypedDict, closed=True):
    code: NotRequired[
        "capo_sagemaker.types.move_cluster_nodes_error_code.MoveClusterNodesErrorCode"
    ]
    """<p>The error code associated with the error encountered when moving the node. The error code is one of the following values:</p> <ul> <li> <p> <code>NodeIdNotFound</code>: The node does not exist in the source instance group.</p> </li> <li> <p> <code>InvalidNodeStatus</code>: The node is not in a state that allows the move. For example, the node is not <code>Running</code>, is not in a subnet of the target instance group, or has an attached Amazon EBS volume that you must detach first.</p> </li> <li> <p> <code>NodeIdInUse</code>: Another operation is already in progress for this node. Wait for the operation to complete before retrying.</p> </li> <li> <p> <code>NodeInstanceTypeMismatch</code>: The target instance group does not support the node's instance type.</p> </li> </ul>"""
    message: NotRequired["capo_sagemaker.types.string.String"]
    """<p>A human-readable message describing the error encountered when moving the node.</p>"""
    node_logical_id: NotRequired[
        "capo_sagemaker.types.cluster_node_logical_id.ClusterNodeLogicalId"
    ]
    """<p>The <code>NodeLogicalId</code> of the node that could not be moved.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: MoveClusterNodeLogicalIdsError) -> dict:
    out: dict = {}
    if "code" in value:
        import capo_sagemaker.types.move_cluster_nodes_error_code

        out["Code"] = (
            capo_sagemaker.types.move_cluster_nodes_error_code.serialize_aws_json_1_1(
                value["code"]
            )
        )
    if "message" in value:
        out["Message"] = value["message"]
    if "node_logical_id" in value:
        out["NodeLogicalId"] = value["node_logical_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> MoveClusterNodeLogicalIdsError:
    out: MoveClusterNodeLogicalIdsError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_sagemaker.types.move_cluster_nodes_error_code

        out["code"] = (
            capo_sagemaker.types.move_cluster_nodes_error_code.deserialize_aws_json_1_1(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("NodeLogicalId") is not None:
        out["node_logical_id"] = data["NodeLogicalId"]
    return out
