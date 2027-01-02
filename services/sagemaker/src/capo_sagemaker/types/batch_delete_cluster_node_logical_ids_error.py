"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchDeleteClusterNodeLogicalIdsError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_delete_cluster_nodes_error_code
    import capo_sagemaker.types.cluster_node_logical_id
    import capo_sagemaker.types.string


class BatchDeleteClusterNodeLogicalIdsError(TypedDict, closed=True):
    code: NotRequired[
        "capo_sagemaker.types.batch_delete_cluster_nodes_error_code.BatchDeleteClusterNodesErrorCode"
    ]
    """<p>The error code associated with the failure. Possible values include <code>NodeLogicalIdNotFound</code>, <code>InvalidNodeStatus</code>, and <code>InternalError</code>.</p>"""
    message: NotRequired["capo_sagemaker.types.string.String"]
    """<p>A descriptive message providing additional details about the error.</p>"""
    node_logical_id: NotRequired[
        "capo_sagemaker.types.cluster_node_logical_id.ClusterNodeLogicalId"
    ]
    """<p>The <code>NodeLogicalId</code> of the node that could not be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteClusterNodeLogicalIdsError:
    out: BatchDeleteClusterNodeLogicalIdsError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_sagemaker.types.batch_delete_cluster_nodes_error_code

        out["code"] = (
            capo_sagemaker.types.batch_delete_cluster_nodes_error_code._deserialize_aws_json_1_1(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("NodeLogicalId") is not None:
        out["node_logical_id"] = data["NodeLogicalId"]
    return out
