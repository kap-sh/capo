"""Generated from Smithy shape ``com.amazonaws.sagemaker#MoveClusterNodesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_arn
    import capo_sagemaker.types.cluster_instance_group_name
    import capo_sagemaker.types.move_cluster_node_ids
    import capo_sagemaker.types.move_cluster_node_logical_ids
    import capo_sagemaker.types.move_cluster_nodes_instance_count
    import capo_sagemaker.types.string


class MoveClusterNodesRequest(TypedDict, closed=True):
    source_cluster_arn: NotRequired["capo_sagemaker.types.cluster_arn.ClusterArn"]
    """<p>The Amazon Resource Name (ARN) of the HyperPod cluster that the nodes are moved from.</p>"""
    source_instance_group_name: NotRequired[
        "capo_sagemaker.types.cluster_instance_group_name.ClusterInstanceGroupName"
    ]
    """<p>The name of the instance group in the source cluster that the nodes are moved from.</p>"""
    target_cluster_arn: NotRequired["capo_sagemaker.types.cluster_arn.ClusterArn"]
    """<p>The Amazon Resource Name (ARN) of the HyperPod cluster that the nodes are moved to. The target cluster must be in the same account and Region as the source cluster, and can be the same cluster as the source.</p>"""
    target_instance_group_name: NotRequired[
        "capo_sagemaker.types.cluster_instance_group_name.ClusterInstanceGroupName"
    ]
    """<p>The name of the instance group in the target cluster that the nodes are moved to. If the target cluster is the same as the source cluster, the target instance group must be different from the source instance group.</p>"""
    instance_count: NotRequired[
        "capo_sagemaker.types.move_cluster_nodes_instance_count.MoveClusterNodesInstanceCount"
    ]
    """<p>The number of nodes to move, from 1 to 50. HyperPod selects the nodes from the source instance group. If fewer than this number of nodes are eligible to move, the request fails and no nodes are moved. Specify exactly one of <code>NodeIds</code>, <code>NodeLogicalIds</code>, or <code>InstanceCount</code>.</p>"""
    node_ids: NotRequired[
        "capo_sagemaker.types.move_cluster_node_ids.MoveClusterNodeIds"
    ]
    """<p>A list of instance IDs of the nodes to move. You can specify up to 50 instance IDs. Each node is evaluated separately, so some nodes can be moved while others fail. The request fails if moving the eligible nodes would reduce the source instance group below its minimum instance count. Specify exactly one of <code>NodeIds</code>, <code>NodeLogicalIds</code>, or <code>InstanceCount</code>.</p>"""
    node_logical_ids: NotRequired[
        "capo_sagemaker.types.move_cluster_node_logical_ids.MoveClusterNodeLogicalIds"
    ]
    """<p>A list of <code>NodeLogicalIds</code> of the nodes to move. You can specify up to 50 <code>NodeLogicalIds</code>. Each node is evaluated separately, so some nodes can be moved while others fail. The request fails if moving the eligible nodes would reduce the source instance group below its minimum instance count. Specify exactly one of <code>NodeIds</code>, <code>NodeLogicalIds</code>, or <code>InstanceCount</code>.</p>"""
    client_token: NotRequired["capo_sagemaker.types.string.String"]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry the request with the same client token and the same parameters within 8 hours, the service returns the original response. It doesn't start a new move. If you reuse a client token with different parameters, the request fails.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: MoveClusterNodesRequest) -> dict:
    out: dict = {}
    if "source_cluster_arn" in value:
        out["SourceClusterArn"] = value["source_cluster_arn"]
    if "source_instance_group_name" in value:
        out["SourceInstanceGroupName"] = value["source_instance_group_name"]
    if "target_cluster_arn" in value:
        out["TargetClusterArn"] = value["target_cluster_arn"]
    if "target_instance_group_name" in value:
        out["TargetInstanceGroupName"] = value["target_instance_group_name"]
    if "instance_count" in value:
        out["InstanceCount"] = value["instance_count"]
    if "node_ids" in value:
        import capo_sagemaker.types.move_cluster_node_ids

        out["NodeIds"] = (
            capo_sagemaker.types.move_cluster_node_ids.serialize_aws_json_1_1(
                value["node_ids"]
            )
        )
    if "node_logical_ids" in value:
        import capo_sagemaker.types.move_cluster_node_logical_ids

        out["NodeLogicalIds"] = (
            capo_sagemaker.types.move_cluster_node_logical_ids.serialize_aws_json_1_1(
                value["node_logical_ids"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> MoveClusterNodesRequest:
    out: MoveClusterNodesRequest = {}  # type: ignore[typeddict-item]
    if data.get("SourceClusterArn") is not None:
        out["source_cluster_arn"] = data["SourceClusterArn"]
    if data.get("SourceInstanceGroupName") is not None:
        out["source_instance_group_name"] = data["SourceInstanceGroupName"]
    if data.get("TargetClusterArn") is not None:
        out["target_cluster_arn"] = data["TargetClusterArn"]
    if data.get("TargetInstanceGroupName") is not None:
        out["target_instance_group_name"] = data["TargetInstanceGroupName"]
    if data.get("InstanceCount") is not None:
        out["instance_count"] = data["InstanceCount"]
    if data.get("NodeIds") is not None:
        import capo_sagemaker.types.move_cluster_node_ids

        out["node_ids"] = (
            capo_sagemaker.types.move_cluster_node_ids.deserialize_aws_json_1_1(
                data["NodeIds"]
            )
        )
    if data.get("NodeLogicalIds") is not None:
        import capo_sagemaker.types.move_cluster_node_logical_ids

        out["node_logical_ids"] = (
            capo_sagemaker.types.move_cluster_node_logical_ids.deserialize_aws_json_1_1(
                data["NodeLogicalIds"]
            )
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
