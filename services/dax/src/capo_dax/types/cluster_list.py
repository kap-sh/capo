"""Generated from Smithy shape ``com.amazonaws.dax#ClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.cluster

ClusterList: TypeAlias = list["capo_dax.types.cluster.Cluster"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterList:
    import capo_dax.types.cluster

    out: ClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dax.types.cluster._deserialize_aws_json_1_1(item))
    return out
