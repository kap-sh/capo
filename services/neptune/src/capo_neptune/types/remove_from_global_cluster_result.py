"""Generated from Smithy shape ``com.amazonaws.neptune#RemoveFromGlobalClusterResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.global_cluster


class RemoveFromGlobalClusterResult(TypedDict, closed=True):
    global_cluster: NotRequired["capo_neptune.types.global_cluster.GlobalCluster"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RemoveFromGlobalClusterResult:
    out: RemoveFromGlobalClusterResult = {}  # type: ignore[typeddict-item]
    child_global_cluster = el.find("GlobalCluster")
    if child_global_cluster is not None:
        import capo_neptune.types.global_cluster

        out["global_cluster"] = capo_neptune.types.global_cluster._deserialize_query(
            child_global_cluster
        )
    return out
