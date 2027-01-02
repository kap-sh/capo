"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterNodeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_image_version_status
    import capo_sagemaker.types.cluster_instance_group_name
    import capo_sagemaker.types.cluster_instance_status_details
    import capo_sagemaker.types.cluster_instance_type
    import capo_sagemaker.types.cluster_private_dns_hostname
    import capo_sagemaker.types.image_release_version
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.ultra_server_info


class ClusterNodeSummary(TypedDict, closed=True):
    instance_group_name: NotRequired[
        "capo_sagemaker.types.cluster_instance_group_name.ClusterInstanceGroupName"
    ]
    """<p>The name of the instance group in which the instance is.</p>"""
    instance_id: NotRequired["str"]
    """<p>The ID of the instance.</p>"""
    node_logical_id: NotRequired["str"]
    """<p>A unique identifier for the node that persists throughout its lifecycle, from provisioning request to termination. This identifier can be used to track the node even before it has an assigned <code>InstanceId</code>. This field is only included when <code>IncludeNodeLogicalIds</code> is set to <code>True</code> in the <code>ListClusterNodes</code> request.</p>"""
    instance_type: NotRequired[
        "capo_sagemaker.types.cluster_instance_type.ClusterInstanceType"
    ]
    """<p>The type of the instance.</p>"""
    launch_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the instance is launched.</p>"""
    last_software_update_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when SageMaker last updated the software of the instances in the cluster.</p>"""
    instance_status: NotRequired[
        "capo_sagemaker.types.cluster_instance_status_details.ClusterInstanceStatusDetails"
    ]
    """<p>The status of the instance.</p>"""
    ultra_server_info: NotRequired[
        "capo_sagemaker.types.ultra_server_info.UltraServerInfo"
    ]
    """<p>Contains information about the UltraServer.</p>"""
    private_dns_hostname: NotRequired[
        "capo_sagemaker.types.cluster_private_dns_hostname.ClusterPrivateDnsHostname"
    ]
    """<p>The private DNS hostname of the SageMaker HyperPod cluster node.</p>"""
    current_image_release_version: NotRequired[
        "capo_sagemaker.types.image_release_version.ImageReleaseVersion"
    ]
    """<p>The version of the HyperPod-managed AMI currently running on the node.</p>"""
    image_version_status: NotRequired[
        "capo_sagemaker.types.cluster_image_version_status.ClusterImageVersionStatus"
    ]
    """<p>The status of the image version for the cluster node.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterNodeSummary:
    out: ClusterNodeSummary = {}  # type: ignore[typeddict-item]
    if data.get("InstanceGroupName") is not None:
        out["instance_group_name"] = data["InstanceGroupName"]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("NodeLogicalId") is not None:
        out["node_logical_id"] = data["NodeLogicalId"]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.cluster_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.cluster_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("LaunchTime") is not None:
        import capo_sagemaker.types.timestamp

        out["launch_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["LaunchTime"]
        )
    if data.get("LastSoftwareUpdateTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_software_update_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastSoftwareUpdateTime"]
            )
        )
    if data.get("InstanceStatus") is not None:
        import capo_sagemaker.types.cluster_instance_status_details

        out["instance_status"] = (
            capo_sagemaker.types.cluster_instance_status_details._deserialize_aws_json_1_1(
                data["InstanceStatus"]
            )
        )
    if data.get("UltraServerInfo") is not None:
        import capo_sagemaker.types.ultra_server_info

        out["ultra_server_info"] = (
            capo_sagemaker.types.ultra_server_info._deserialize_aws_json_1_1(
                data["UltraServerInfo"]
            )
        )
    if data.get("PrivateDnsHostname") is not None:
        out["private_dns_hostname"] = data["PrivateDnsHostname"]
    if data.get("CurrentImageReleaseVersion") is not None:
        out["current_image_release_version"] = data["CurrentImageReleaseVersion"]
    if data.get("ImageVersionStatus") is not None:
        import capo_sagemaker.types.cluster_image_version_status

        out["image_version_status"] = (
            capo_sagemaker.types.cluster_image_version_status._deserialize_aws_json_1_1(
                data["ImageVersionStatus"]
            )
        )
    return out
