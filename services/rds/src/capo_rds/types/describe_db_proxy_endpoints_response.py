"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDBProxyEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_proxy_endpoint_list
    import capo_rds.types.string


class DescribeDBProxyEndpointsResponse(TypedDict, closed=True):
    db_proxy_endpoints: NotRequired[
        "capo_rds.types.db_proxy_endpoint_list.DBProxyEndpointList"
    ]
    """<p>The list of <code>ProxyEndpoint</code> objects returned by the API operation.</p>"""
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeDBProxyEndpointsResponse:
    out: DescribeDBProxyEndpointsResponse = {}  # type: ignore[typeddict-item]
    child_db_proxy_endpoints = el.find("DBProxyEndpoints")
    if child_db_proxy_endpoints is not None:
        import capo_rds.types.db_proxy_endpoint_list

        out["db_proxy_endpoints"] = (
            capo_rds.types.db_proxy_endpoint_list._deserialize_query(
                child_db_proxy_endpoints
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
