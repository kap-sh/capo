"""Generated from Smithy shape ``com.amazonaws.route53#DisableHostedZoneDNSSECRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.resource_id


class DisableHostedZoneDNSSECRequest(TypedDict, closed=True):
    hosted_zone_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>A unique string used to identify a hosted zone.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DisableHostedZoneDNSSECRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
