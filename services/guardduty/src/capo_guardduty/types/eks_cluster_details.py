"""Generated from Smithy shape ``com.amazonaws.guardduty#EksClusterDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string
    import capo_guardduty.types.tags
    import capo_guardduty.types.timestamp


class EksClusterDetails(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>EKS cluster name.</p>"""
    arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>EKS cluster ARN.</p>"""
    vpc_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The VPC ID to which the EKS cluster is attached.</p>"""
    status: NotRequired["capo_guardduty.types.string.String"]
    """<p>The EKS cluster status.</p>"""
    tags: NotRequired["capo_guardduty.types.tags.Tags"]
    """<p>The EKS cluster tags.</p>"""
    created_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the EKS cluster was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EksClusterDetails:
    out: EksClusterDetails = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("tags") is not None:
        import capo_guardduty.types.tags

        out["tags"] = capo_guardduty.types.tags._deserialize_json(data["tags"])
    if data.get("createdAt") is not None:
        import capo_guardduty.types.timestamp

        out["created_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    return out
