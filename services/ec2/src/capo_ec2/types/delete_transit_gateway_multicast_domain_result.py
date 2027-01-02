"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteTransitGatewayMulticastDomainResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_multicast_domain


class DeleteTransitGatewayMulticastDomainResult(TypedDict, closed=True):
    transit_gateway_multicast_domain: NotRequired[
        "capo_ec2.types.transit_gateway_multicast_domain.TransitGatewayMulticastDomain"
    ]
    """<p>Information about the deleted transit gateway multicast domain.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteTransitGatewayMulticastDomainResult:
    out: DeleteTransitGatewayMulticastDomainResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_multicast_domain = el.find("transitGatewayMulticastDomain")
    if child_transit_gateway_multicast_domain is not None:
        import capo_ec2.types.transit_gateway_multicast_domain

        out["transit_gateway_multicast_domain"] = (
            capo_ec2.types.transit_gateway_multicast_domain._deserialize_ec2_query(
                child_transit_gateway_multicast_domain
            )
        )
    return out
