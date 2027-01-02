"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.virtual_edge_network_gateway_id

VirtualEdgeNetworkGatewayIdList: TypeAlias = list[
    "capo_ec2.types.virtual_edge_network_gateway_id.VirtualEdgeNetworkGatewayId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
