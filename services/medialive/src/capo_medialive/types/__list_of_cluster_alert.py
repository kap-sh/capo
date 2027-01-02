"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfClusterAlert``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.cluster_alert

__listOfClusterAlert: TypeAlias = list[
    "capo_medialive.types.cluster_alert.ClusterAlert"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfClusterAlert:
    import capo_medialive.types.cluster_alert

    out: __listOfClusterAlert = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.cluster_alert._deserialize_json(item))
    return out
