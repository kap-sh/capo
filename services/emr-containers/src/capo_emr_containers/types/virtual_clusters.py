"""Generated from Smithy shape ``com.amazonaws.emrcontainers#VirtualClusters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_containers.types.virtual_cluster

VirtualClusters: TypeAlias = list[
    "capo_emr_containers.types.virtual_cluster.VirtualCluster"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> VirtualClusters:
    import capo_emr_containers.types.virtual_cluster

    out: VirtualClusters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr_containers.types.virtual_cluster.deserialize_json(item))
    return out
