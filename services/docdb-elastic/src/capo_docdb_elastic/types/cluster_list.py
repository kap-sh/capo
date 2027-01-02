"""Generated from Smithy shape ``com.amazonaws.docdbelastic#ClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_docdb_elastic.types.cluster_in_list

ClusterList: TypeAlias = list["capo_docdb_elastic.types.cluster_in_list.ClusterInList"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ClusterList:
    import capo_docdb_elastic.types.cluster_in_list

    out: ClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_docdb_elastic.types.cluster_in_list._deserialize_json(item))
    return out
