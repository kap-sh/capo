"""Generated from Smithy shape ``com.amazonaws.ec2#RegisterTransitGatewayMulticastGroupSourcesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_multicast_registered_group_sources


class RegisterTransitGatewayMulticastGroupSourcesResult(TypedDict, closed=True):
    registered_multicast_group_sources: NotRequired[
        "capo_ec2.types.transit_gateway_multicast_registered_group_sources.TransitGatewayMulticastRegisteredGroupSources"
    ]
    """<p>Information about the transit gateway multicast group sources.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> RegisterTransitGatewayMulticastGroupSourcesResult:
    out: RegisterTransitGatewayMulticastGroupSourcesResult = {}  # type: ignore[typeddict-item]
    child_registered_multicast_group_sources = el.find(
        "registeredMulticastGroupSources"
    )
    if child_registered_multicast_group_sources is not None:
        import capo_ec2.types.transit_gateway_multicast_registered_group_sources

        out["registered_multicast_group_sources"] = (
            capo_ec2.types.transit_gateway_multicast_registered_group_sources._deserialize_ec2_query(
                child_registered_multicast_group_sources
            )
        )
    return out
