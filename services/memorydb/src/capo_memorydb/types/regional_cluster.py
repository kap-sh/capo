"""Generated from Smithy shape ``com.amazonaws.memorydb#RegionalCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string


class RegionalCluster(TypedDict, closed=True):
    cluster_name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the Regional cluster</p>"""
    region: NotRequired["capo_memorydb.types.string.String"]
    """<p>The Region the current Regional cluster is assigned to.</p>"""
    status: NotRequired["capo_memorydb.types.string.String"]
    """<p>The status of the Regional cluster.</p>"""
    arn: NotRequired["capo_memorydb.types.string.String"]
    """<p>The Amazon Resource Name (ARN) the Regional cluster</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegionalCluster:
    out: RegionalCluster = {}  # type: ignore[typeddict-item]
    if data.get("ClusterName") is not None:
        out["cluster_name"] = data["ClusterName"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RegionalCluster:
    out: RegionalCluster = {}  # type: ignore[typeddict-item]
    if data.get("ClusterName") is not None:
        out["cluster_name"] = data["ClusterName"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    return out
