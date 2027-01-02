"""Generated from Smithy shape ``com.amazonaws.sagemaker#AttachClusterNodeVolumeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_arn
    import capo_sagemaker.types.cluster_node_id
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.volume_attachment_status
    import capo_sagemaker.types.volume_device_name
    import capo_sagemaker.types.volume_id


class AttachClusterNodeVolumeResponse(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_sagemaker.types.cluster_arn.ClusterArn"]
    """<p> The Amazon Resource Name (ARN) of your SageMaker HyperPod cluster where the volume attachment operation was performed. </p>"""
    node_id: NotRequired["capo_sagemaker.types.cluster_node_id.ClusterNodeId"]
    """<p> The unique identifier of the cluster node where your volume was attached. </p>"""
    volume_id: NotRequired["capo_sagemaker.types.volume_id.VolumeId"]
    """<p> The unique identifier of your EBS volume that was attached. </p>"""
    attach_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p> The timestamp when the volume attachment operation was initiated by the SageMaker HyperPod service. </p>"""
    status: NotRequired[
        "capo_sagemaker.types.volume_attachment_status.VolumeAttachmentStatus"
    ]
    """<p> The current status of your volume attachment operation. </p>"""
    device_name: NotRequired["capo_sagemaker.types.volume_device_name.VolumeDeviceName"]
    """<p> The device name assigned to your attached volume on the target instance. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AttachClusterNodeVolumeResponse:
    out: AttachClusterNodeVolumeResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    if data.get("VolumeId") is not None:
        out["volume_id"] = data["VolumeId"]
    if data.get("AttachTime") is not None:
        import capo_sagemaker.types.timestamp

        out["attach_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["AttachTime"]
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.volume_attachment_status

        out["status"] = (
            capo_sagemaker.types.volume_attachment_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("DeviceName") is not None:
        out["device_name"] = data["DeviceName"]
    return out
