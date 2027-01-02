"""Generated from Smithy shape ``com.amazonaws.memorydb#UnprocessedCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string


class UnprocessedCluster(TypedDict, closed=True):
    cluster_name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the cluster</p>"""
    error_type: NotRequired["capo_memorydb.types.string.String"]
    """<p>The error type associated with the update failure</p>"""
    error_message: NotRequired["capo_memorydb.types.string.String"]
    """<p>The error message associated with the update failure</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UnprocessedCluster:
    out: UnprocessedCluster = {}  # type: ignore[typeddict-item]
    if data.get("ClusterName") is not None:
        out["cluster_name"] = data["ClusterName"]
    if data.get("ErrorType") is not None:
        out["error_type"] = data["ErrorType"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UnprocessedCluster:
    out: UnprocessedCluster = {}  # type: ignore[typeddict-item]
    if data.get("ClusterName") is not None:
        out["cluster_name"] = data["ClusterName"]
    if data.get("ErrorType") is not None:
        out["error_type"] = data["ErrorType"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
