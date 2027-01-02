"""Generated from Smithy shape ``com.amazonaws.sagemaker#DetachClusterNodeVolumeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_arn
    import capo_sagemaker.types.cluster_node_id
    import capo_sagemaker.types.volume_id


class DetachClusterNodeVolumeRequest(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_sagemaker.types.cluster_arn.ClusterArn"]
    """<p> The Amazon Resource Name (ARN) of your SageMaker HyperPod cluster containing the target node. Your cluster must use EKS as the orchestration and be in the <code>InService</code> state. </p>"""
    node_id: NotRequired["capo_sagemaker.types.cluster_node_id.ClusterNodeId"]
    """<p> The unique identifier of the cluster node from which you want to detach the volume. </p>"""
    volume_id: NotRequired["capo_sagemaker.types.volume_id.VolumeId"]
    """<p> The unique identifier of your EBS volume that you want to detach. Your volume must be currently attached to the specified node. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DetachClusterNodeVolumeRequest) -> dict:
    out: dict = {}
    if "cluster_arn" in value:
        out["ClusterArn"] = value["cluster_arn"]
    if "node_id" in value:
        out["NodeId"] = value["node_id"]
    if "volume_id" in value:
        out["VolumeId"] = value["volume_id"]
    return out
