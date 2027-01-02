"""Generated from Smithy shape ``com.amazonaws.memorydb#RegionalClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.regional_cluster

RegionalClusterList: TypeAlias = list[
    "capo_memorydb.types.regional_cluster.RegionalCluster"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegionalClusterList:
    import capo_memorydb.types.regional_cluster

    out: RegionalClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.regional_cluster._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RegionalClusterList:
    import capo_memorydb.types.regional_cluster

    out: RegionalClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.regional_cluster._deserialize_cbor(item))
    return out
