"""Generated from Smithy shape ``com.amazonaws.rds#GlobalClustersMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.global_cluster_list
    import capo_rds.types.string


class GlobalClustersMessage(TypedDict, closed=True):
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>An optional pagination token provided by a previous <code>DescribeGlobalClusters</code> request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    global_clusters: NotRequired["capo_rds.types.global_cluster_list.GlobalClusterList"]
    """<p>The list of global clusters returned by this request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GlobalClustersMessage:
    out: GlobalClustersMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_global_clusters = el.find("GlobalClusters")
    if child_global_clusters is not None:
        import capo_rds.types.global_cluster_list

        out["global_clusters"] = capo_rds.types.global_cluster_list._deserialize_query(
            child_global_clusters
        )
    return out
