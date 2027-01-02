"""Generated from Smithy shape ``com.amazonaws.ec2#GetTransitGatewayMulticastDomainAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_multicast_domain_association_list


class GetTransitGatewayMulticastDomainAssociationsResult(TypedDict, closed=True):
    multicast_domain_associations: NotRequired[
        "capo_ec2.types.transit_gateway_multicast_domain_association_list.TransitGatewayMulticastDomainAssociationList"
    ]
    """<p>Information about the multicast domain associations.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> GetTransitGatewayMulticastDomainAssociationsResult:
    out: GetTransitGatewayMulticastDomainAssociationsResult = {}  # type: ignore[typeddict-item]
    child_multicast_domain_associations = el.find("multicastDomainAssociations")
    if child_multicast_domain_associations is not None:
        import capo_ec2.types.transit_gateway_multicast_domain_association_list

        out["multicast_domain_associations"] = (
            capo_ec2.types.transit_gateway_multicast_domain_association_list._deserialize_ec2_query(
                child_multicast_domain_associations
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
