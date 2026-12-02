"""Generated from Smithy shape ``com.amazonaws.sagemaker#MoveClusterNodesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.move_cluster_node_ids
    import capo_sagemaker.types.move_cluster_node_logical_ids
    import capo_sagemaker.types.move_cluster_node_logical_ids_error_list
    import capo_sagemaker.types.move_cluster_nodes_error_list


class MoveClusterNodesResponse(TypedDict, closed=True):
    successful: NotRequired[
        "capo_sagemaker.types.move_cluster_node_ids.MoveClusterNodeIds"
    ]
    """<p>This list contains the instance IDs of the nodes that were accepted for the move. The response includes this list when you specify <code>NodeIds</code> or <code>InstanceCount</code>.</p>"""
    failed: NotRequired[
        "capo_sagemaker.types.move_cluster_nodes_error_list.MoveClusterNodesErrorList"
    ]
    """<p>The instance IDs that could not be moved, each with an error code and message. The response includes this list when you specify <code>NodeIds</code>. If none of the specified nodes can be moved, the request fails and no nodes are moved.</p>"""
    successful_node_logical_ids: NotRequired[
        "capo_sagemaker.types.move_cluster_node_logical_ids.MoveClusterNodeLogicalIds"
    ]
    """<p>The <code>NodeLogicalIds</code> of the nodes that were accepted for the move. The response includes this list when you specify <code>NodeLogicalIds</code>.</p>"""
    failed_node_logical_ids: NotRequired[
        "capo_sagemaker.types.move_cluster_node_logical_ids_error_list.MoveClusterNodeLogicalIdsErrorList"
    ]
    """<p>The <code>NodeLogicalIds</code> that could not be moved, each with an error code and message. The response includes this list when you specify <code>NodeLogicalIds</code>. If none of the specified nodes can be moved, the request fails and no nodes are moved.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: MoveClusterNodesResponse) -> dict:
    out: dict = {}
    if "successful" in value:
        import capo_sagemaker.types.move_cluster_node_ids

        out["Successful"] = (
            capo_sagemaker.types.move_cluster_node_ids.serialize_aws_json_1_1(
                value["successful"]
            )
        )
    if "failed" in value:
        import capo_sagemaker.types.move_cluster_nodes_error_list

        out["Failed"] = (
            capo_sagemaker.types.move_cluster_nodes_error_list.serialize_aws_json_1_1(
                value["failed"]
            )
        )
    if "successful_node_logical_ids" in value:
        import capo_sagemaker.types.move_cluster_node_logical_ids

        out["SuccessfulNodeLogicalIds"] = (
            capo_sagemaker.types.move_cluster_node_logical_ids.serialize_aws_json_1_1(
                value["successful_node_logical_ids"]
            )
        )
    if "failed_node_logical_ids" in value:
        import capo_sagemaker.types.move_cluster_node_logical_ids_error_list

        out["FailedNodeLogicalIds"] = (
            capo_sagemaker.types.move_cluster_node_logical_ids_error_list.serialize_aws_json_1_1(
                value["failed_node_logical_ids"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> MoveClusterNodesResponse:
    out: MoveClusterNodesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Successful") is not None:
        import capo_sagemaker.types.move_cluster_node_ids

        out["successful"] = (
            capo_sagemaker.types.move_cluster_node_ids.deserialize_aws_json_1_1(
                data["Successful"]
            )
        )
    if data.get("Failed") is not None:
        import capo_sagemaker.types.move_cluster_nodes_error_list

        out["failed"] = (
            capo_sagemaker.types.move_cluster_nodes_error_list.deserialize_aws_json_1_1(
                data["Failed"]
            )
        )
    if data.get("SuccessfulNodeLogicalIds") is not None:
        import capo_sagemaker.types.move_cluster_node_logical_ids

        out["successful_node_logical_ids"] = (
            capo_sagemaker.types.move_cluster_node_logical_ids.deserialize_aws_json_1_1(
                data["SuccessfulNodeLogicalIds"]
            )
        )
    if data.get("FailedNodeLogicalIds") is not None:
        import capo_sagemaker.types.move_cluster_node_logical_ids_error_list

        out["failed_node_logical_ids"] = (
            capo_sagemaker.types.move_cluster_node_logical_ids_error_list.deserialize_aws_json_1_1(
                data["FailedNodeLogicalIds"]
            )
        )
    return out
