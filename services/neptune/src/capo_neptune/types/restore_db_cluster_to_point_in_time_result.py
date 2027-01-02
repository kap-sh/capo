"""Generated from Smithy shape ``com.amazonaws.neptune#RestoreDBClusterToPointInTimeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_cluster


class RestoreDBClusterToPointInTimeResult(TypedDict, closed=True):
    db_cluster: NotRequired["capo_neptune.types.db_cluster.DBCluster"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RestoreDBClusterToPointInTimeResult:
    out: RestoreDBClusterToPointInTimeResult = {}  # type: ignore[typeddict-item]
    child_db_cluster = el.find("DBCluster")
    if child_db_cluster is not None:
        import capo_neptune.types.db_cluster

        out["db_cluster"] = capo_neptune.types.db_cluster._deserialize_query(
            child_db_cluster
        )
    return out
