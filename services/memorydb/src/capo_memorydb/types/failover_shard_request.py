"""Generated from Smithy shape ``com.amazonaws.memorydb#FailoverShardRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string


class FailoverShardRequest(TypedDict, closed=True):
    cluster_name: "capo_memorydb.types.string.String"
    """<p>The cluster being failed over.</p>"""
    shard_name: "capo_memorydb.types.string.String"
    """<p>The name of the shard.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FailoverShardRequest) -> dict:
    out: dict = {}
    out["ClusterName"] = value["cluster_name"]
    out["ShardName"] = value["shard_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FailoverShardRequest) -> dict:
    out: dict = {}
    out["ClusterName"] = value["cluster_name"]
    out["ShardName"] = value["shard_name"]
    return out
