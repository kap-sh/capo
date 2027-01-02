"""Generated from Smithy shape ``com.amazonaws.dsql#ClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dsql.types.cluster_summary

ClusterList: TypeAlias = list["capo_dsql.types.cluster_summary.ClusterSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ClusterList:
    import capo_dsql.types.cluster_summary

    out: ClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dsql.types.cluster_summary._deserialize_json(item))
    return out
