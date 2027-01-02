"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayRouteTableVpcAssociationIdSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_route_table_vpc_association_id

LocalGatewayRouteTableVpcAssociationIdSet: TypeAlias = list[
    "capo_ec2.types.local_gateway_route_table_vpc_association_id.LocalGatewayRouteTableVpcAssociationId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LocalGatewayRouteTableVpcAssociationIdSet,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
