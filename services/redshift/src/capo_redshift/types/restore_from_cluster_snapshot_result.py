"""Generated from Smithy shape ``com.amazonaws.redshift#RestoreFromClusterSnapshotResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster


class RestoreFromClusterSnapshotResult(TypedDict, closed=True):
    cluster: NotRequired["capo_redshift.types.cluster.Cluster"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RestoreFromClusterSnapshotResult:
    out: RestoreFromClusterSnapshotResult = {}  # type: ignore[typeddict-item]
    child_cluster = el.find("Cluster")
    if child_cluster is not None:
        import capo_redshift.types.cluster

        out["cluster"] = capo_redshift.types.cluster._deserialize_query(child_cluster)
    return out


def _redact_sensitive(value: RestoreFromClusterSnapshotResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cluster" in value:
        import capo_redshift.types.cluster

        out["cluster"] = capo_redshift.types.cluster._redact_sensitive(value["cluster"])
    return out
