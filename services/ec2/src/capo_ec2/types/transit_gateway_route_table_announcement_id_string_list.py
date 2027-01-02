"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRouteTableAnnouncementIdStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_route_table_announcement_id

TransitGatewayRouteTableAnnouncementIdStringList: TypeAlias = list[
    "capo_ec2.types.transit_gateway_route_table_announcement_id.TransitGatewayRouteTableAnnouncementId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TransitGatewayRouteTableAnnouncementIdStringList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
