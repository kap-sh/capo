"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteTransitGatewayRouteTableAnnouncementResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_route_table_announcement


class DeleteTransitGatewayRouteTableAnnouncementResult(TypedDict, closed=True):
    transit_gateway_route_table_announcement: NotRequired[
        "capo_ec2.types.transit_gateway_route_table_announcement.TransitGatewayRouteTableAnnouncement"
    ]
    """<p>Provides details about a deleted transit gateway route table.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DeleteTransitGatewayRouteTableAnnouncementResult:
    out: DeleteTransitGatewayRouteTableAnnouncementResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_route_table_announcement = el.find(
        "transitGatewayRouteTableAnnouncement"
    )
    if child_transit_gateway_route_table_announcement is not None:
        import capo_ec2.types.transit_gateway_route_table_announcement

        out["transit_gateway_route_table_announcement"] = (
            capo_ec2.types.transit_gateway_route_table_announcement._deserialize_ec2_query(
                child_transit_gateway_route_table_announcement
            )
        )
    return out
