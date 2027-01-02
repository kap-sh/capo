"""Generated from Smithy shape ``com.amazonaws.memorydb#UnprocessedClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.unprocessed_cluster

UnprocessedClusterList: TypeAlias = list[
    "capo_memorydb.types.unprocessed_cluster.UnprocessedCluster"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnprocessedClusterList:
    import capo_memorydb.types.unprocessed_cluster

    out: UnprocessedClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_memorydb.types.unprocessed_cluster._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> UnprocessedClusterList:
    import capo_memorydb.types.unprocessed_cluster

    out: UnprocessedClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.unprocessed_cluster._deserialize_cbor(item))
    return out
