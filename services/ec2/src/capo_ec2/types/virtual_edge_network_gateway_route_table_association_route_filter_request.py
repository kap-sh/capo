"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer


class VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest(
    TypedDict, closed=True
):
    max_prefix_length: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The maximum prefix length of routes that route server peers can advertise. Routes that are more specific are filtered out of the forwarding information base (FIB). For IPv4 route tables, the value must be between 12 and 28. For IPv6 route tables, the value must be between 44 and 64. If you don't specify a value, no maximum prefix length applies.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "max_prefix_length" in value:
        pairs.append((f"{key_prefix}MaxPrefixLength", str(value["max_prefix_length"])))


def deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest:
    out: VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest = {}  # type: ignore[typeddict-item]
    child_max_prefix_length = el.find("MaxPrefixLength")
    if child_max_prefix_length is not None:
        out["max_prefix_length"] = int(child_max_prefix_length.text or "")
    return out
