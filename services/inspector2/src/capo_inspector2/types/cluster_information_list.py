"""Generated from Smithy shape ``com.amazonaws.inspector2#ClusterInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cluster_information

ClusterInformationList: TypeAlias = list[
    "capo_inspector2.types.cluster_information.ClusterInformation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ClusterInformationList:
    import capo_inspector2.types.cluster_information

    out: ClusterInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.cluster_information._deserialize_json(item))
    return out
