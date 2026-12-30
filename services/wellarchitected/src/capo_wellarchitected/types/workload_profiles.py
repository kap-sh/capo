"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadProfiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.workload_profile

WorkloadProfiles: TypeAlias = list[
    "capo_wellarchitected.types.workload_profile.WorkloadProfile"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> WorkloadProfiles:
    import capo_wellarchitected.types.workload_profile

    out: WorkloadProfiles = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.workload_profile.deserialize_json(item))
    return out
