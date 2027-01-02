"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeRouteTablesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_table_list
    import capo_ec2.types.string


class DescribeRouteTablesResult(TypedDict, closed=True):
    route_tables: NotRequired["capo_ec2.types.route_table_list.RouteTableList"]
    """<p>Information about the route tables.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeRouteTablesResult:
    out: DescribeRouteTablesResult = {}  # type: ignore[typeddict-item]
    child_route_tables = el.find("routeTableSet")
    if child_route_tables is not None:
        import capo_ec2.types.route_table_list

        out["route_tables"] = capo_ec2.types.route_table_list._deserialize_ec2_query(
            child_route_tables
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
