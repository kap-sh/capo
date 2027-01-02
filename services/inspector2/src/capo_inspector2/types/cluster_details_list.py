"""Generated from Smithy shape ``com.amazonaws.inspector2#ClusterDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cluster_details

ClusterDetailsList: TypeAlias = list[
    "capo_inspector2.types.cluster_details.ClusterDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ClusterDetailsList:
    import capo_inspector2.types.cluster_details

    out: ClusterDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.cluster_details._deserialize_json(item))
    return out
