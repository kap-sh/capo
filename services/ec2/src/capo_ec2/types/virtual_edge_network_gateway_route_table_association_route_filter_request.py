"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer


class VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest(
    TypedDict, closed=True
):
    max_prefix_length: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The maximum prefix length of routes that route server peers can advertise. Routes that are more specific are filtered out of the forwarding information base (FIB). For IPv4 route tables, the value must be between 12 and 28. For IPv6 route tables, the value must be between 44 and 64. If you don't specify a value, no maximum prefix length applies.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "max_prefix_length" in value:
        pairs.append((f"{key_prefix}MaxPrefixLength", str(value["max_prefix_length"])))
