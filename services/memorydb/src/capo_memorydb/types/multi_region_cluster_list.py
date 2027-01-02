"""Generated from Smithy shape ``com.amazonaws.memorydb#MultiRegionClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.multi_region_cluster

MultiRegionClusterList: TypeAlias = list[
    "capo_memorydb.types.multi_region_cluster.MultiRegionCluster"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MultiRegionClusterList:
    import capo_memorydb.types.multi_region_cluster

    out: MultiRegionClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_memorydb.types.multi_region_cluster._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MultiRegionClusterList:
    import capo_memorydb.types.multi_region_cluster

    out: MultiRegionClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.multi_region_cluster._deserialize_cbor(item))
    return out
