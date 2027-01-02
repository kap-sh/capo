"""Generated from Smithy shape ``com.amazonaws.emrcontainers#VirtualClusterStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_containers.types.virtual_cluster_state

VirtualClusterStates: TypeAlias = list[
    "capo_emr_containers.types.virtual_cluster_state.VirtualClusterState"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VirtualClusterStates) -> list:
    import capo_emr_containers.types.virtual_cluster_state

    out: list = []
    for item in value:
        out.append(
            capo_emr_containers.types.virtual_cluster_state._serialize_json(item)
        )
    return out
