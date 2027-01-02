"""Generated from Smithy shape ``com.amazonaws.emrcontainers#VirtualClusters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_containers.types.virtual_cluster

VirtualClusters: TypeAlias = list[
    "capo_emr_containers.types.virtual_cluster.VirtualCluster"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VirtualClusters:
    import capo_emr_containers.types.virtual_cluster

    out: VirtualClusters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr_containers.types.virtual_cluster._deserialize_json(item))
    return out
