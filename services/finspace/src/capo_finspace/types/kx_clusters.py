"""Generated from Smithy shape ``com.amazonaws.finspace#KxClusters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_cluster

KxClusters: TypeAlias = list["capo_finspace.types.kx_cluster.KxCluster"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> KxClusters:
    import capo_finspace.types.kx_cluster

    out: KxClusters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.kx_cluster.deserialize_json(item))
    return out
