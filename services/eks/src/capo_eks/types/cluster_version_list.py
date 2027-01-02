"""Generated from Smithy shape ``com.amazonaws.eks#ClusterVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.cluster_version_information

ClusterVersionList: TypeAlias = list[
    "capo_eks.types.cluster_version_information.ClusterVersionInformation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ClusterVersionList:
    import capo_eks.types.cluster_version_information

    out: ClusterVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.cluster_version_information._deserialize_json(item))
    return out
