"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeRouteServerEndpointsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_server_endpoints_list
    import capo_ec2.types.string


class DescribeRouteServerEndpointsResult(TypedDict, closed=True):
    route_server_endpoints: NotRequired[
        "capo_ec2.types.route_server_endpoints_list.RouteServerEndpointsList"
    ]
    """<p>Information about the described route server endpoints.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeRouteServerEndpointsResult:
    out: DescribeRouteServerEndpointsResult = {}  # type: ignore[typeddict-item]
    child_route_server_endpoints = el.find("routeServerEndpointSet")
    if child_route_server_endpoints is not None:
        import capo_ec2.types.route_server_endpoints_list

        out["route_server_endpoints"] = (
            capo_ec2.types.route_server_endpoints_list._deserialize_ec2_query(
                child_route_server_endpoints
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
