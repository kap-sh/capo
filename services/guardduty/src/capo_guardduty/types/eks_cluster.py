"""Generated from Smithy shape ``com.amazonaws.guardduty#EksCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.cluster_status
    import capo_guardduty.types.ec2_instance_uids
    import capo_guardduty.types.string
    import capo_guardduty.types.timestamp


class EksCluster(TypedDict, closed=True):
    arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the Amazon EKS cluster involved in the finding.</p>"""
    created_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp indicating when the Amazon EKS cluster was created, in UTC format.</p>"""
    status: NotRequired["capo_guardduty.types.cluster_status.ClusterStatus"]
    """<p>The current status of the Amazon EKS cluster.</p>"""
    vpc_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID of the Amazon Virtual Private Cloud (Amazon VPC) associated with the Amazon EKS cluster.</p>"""
    ec2_instance_uids: NotRequired[
        "capo_guardduty.types.ec2_instance_uids.Ec2InstanceUids"
    ]
    """<p>A list of unique identifiers for the Amazon EC2 instances that serve as worker nodes in the Amazon EKS cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EksCluster:
    out: EksCluster = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_guardduty.types.timestamp

        out["created_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("status") is not None:
        import capo_guardduty.types.cluster_status

        out["status"] = capo_guardduty.types.cluster_status._deserialize_json(
            data["status"]
        )
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("ec2InstanceUids") is not None:
        import capo_guardduty.types.ec2_instance_uids

        out["ec2_instance_uids"] = (
            capo_guardduty.types.ec2_instance_uids._deserialize_json(
                data["ec2InstanceUids"]
            )
        )
    return out
