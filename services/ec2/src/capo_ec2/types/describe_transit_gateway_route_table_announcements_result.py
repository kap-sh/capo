"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeTransitGatewayRouteTableAnnouncementsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_route_table_announcement_list


class DescribeTransitGatewayRouteTableAnnouncementsResult(TypedDict, closed=True):
    transit_gateway_route_table_announcements: NotRequired[
        "capo_ec2.types.transit_gateway_route_table_announcement_list.TransitGatewayRouteTableAnnouncementList"
    ]
    """<p>Describes the transit gateway route table announcement.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token for the next page of results.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DescribeTransitGatewayRouteTableAnnouncementsResult:
    out: DescribeTransitGatewayRouteTableAnnouncementsResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_route_table_announcements = el.find(
        "transitGatewayRouteTableAnnouncements"
    )
    if child_transit_gateway_route_table_announcements is not None:
        import capo_ec2.types.transit_gateway_route_table_announcement_list

        out["transit_gateway_route_table_announcements"] = (
            capo_ec2.types.transit_gateway_route_table_announcement_list._deserialize_ec2_query(
                child_transit_gateway_route_table_announcements
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
