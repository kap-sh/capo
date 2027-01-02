"""Generated from Smithy shape ``com.amazonaws.route53#CreateVPCAssociationAuthorizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.resource_id
    import capo_route_53.types.vpc


class CreateVPCAssociationAuthorizationRequest(TypedDict, closed=True):
    hosted_zone_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>The ID of the private hosted zone that you want to authorize associating a VPC with.</p>"""
    vpc: "capo_route_53.types.vpc.VPC"
    """<p>A complex type that contains the VPC ID and region for the VPC that you want to authorize associating with your hosted zone.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateVPCAssociationAuthorizationRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_route_53.types.vpc

    capo_route_53.types.vpc._serialize_xml(value["vpc"], el, "VPC")
