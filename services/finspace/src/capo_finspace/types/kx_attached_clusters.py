"""Generated from Smithy shape ``com.amazonaws.finspace#KxAttachedClusters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_attached_cluster

KxAttachedClusters: TypeAlias = list[
    "capo_finspace.types.kx_attached_cluster.KxAttachedCluster"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KxAttachedClusters:
    import capo_finspace.types.kx_attached_cluster

    out: KxAttachedClusters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.kx_attached_cluster._deserialize_json(item))
    return out
