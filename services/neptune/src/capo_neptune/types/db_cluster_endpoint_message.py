"""Generated from Smithy shape ``com.amazonaws.neptune#DBClusterEndpointMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_cluster_endpoint_list
    import capo_neptune.types.string


class DBClusterEndpointMessage(TypedDict, closed=True):
    marker: NotRequired["capo_neptune.types.string.String"]
    """<p>An optional pagination token provided by a previous <code>DescribeDBClusterEndpoints</code> request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    db_cluster_endpoints: NotRequired[
        "capo_neptune.types.db_cluster_endpoint_list.DBClusterEndpointList"
    ]
    """<p>Contains the details of the endpoints associated with the cluster and matching any filter conditions.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterEndpointMessage:
    out: DBClusterEndpointMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_db_cluster_endpoints = el.find("DBClusterEndpoints")
    if child_db_cluster_endpoints is not None:
        import capo_neptune.types.db_cluster_endpoint_list

        out["db_cluster_endpoints"] = (
            capo_neptune.types.db_cluster_endpoint_list._deserialize_query(
                child_db_cluster_endpoints
            )
        )
    return out
