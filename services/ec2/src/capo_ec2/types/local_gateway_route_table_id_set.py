"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayRouteTableIdSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_routetable_id

LocalGatewayRouteTableIdSet: TypeAlias = list[
    "capo_ec2.types.local_gateway_routetable_id.LocalGatewayRoutetableId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LocalGatewayRouteTableIdSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
