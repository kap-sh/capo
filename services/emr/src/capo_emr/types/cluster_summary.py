"""Generated from Smithy shape ``com.amazonaws.emr#ClusterSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.arn_type
    import capo_emr.types.cluster_id
    import capo_emr.types.cluster_status
    import capo_emr.types.integer
    import capo_emr.types.optional_arn_type
    import capo_emr.types.string


class ClusterSummary(TypedDict, closed=True):
    id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>The unique identifier for the cluster.</p>"""
    name: NotRequired["capo_emr.types.string.String"]
    """<p>The name of the cluster.</p>"""
    status: NotRequired["capo_emr.types.cluster_status.ClusterStatus"]
    """<p>The details about the current status of the cluster.</p>"""
    normalized_instance_hours: NotRequired["capo_emr.types.integer.Integer"]
    """<p>An approximation of the cost of the cluster, represented in m1.small/hours. This value is incremented one time for every hour an m1.small instance runs. Larger instances are weighted more, so an Amazon EC2 instance that is roughly four times more expensive would result in the normalized instance hours being incremented by four. This result is only an approximation and does not reflect the actual billing rate.</p>"""
    cluster_arn: NotRequired["capo_emr.types.arn_type.ArnType"]
    """<p>The Amazon Resource Name of the cluster.</p>"""
    outpost_arn: NotRequired["capo_emr.types.optional_arn_type.OptionalArnType"]
    """<p> The Amazon Resource Name (ARN) of the Outpost where the cluster is launched. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterSummary:
    out: ClusterSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_emr.types.cluster_status

        out["status"] = capo_emr.types.cluster_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("NormalizedInstanceHours") is not None:
        out["normalized_instance_hours"] = data["NormalizedInstanceHours"]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("OutpostArn") is not None:
        out["outpost_arn"] = data["OutpostArn"]
    return out
