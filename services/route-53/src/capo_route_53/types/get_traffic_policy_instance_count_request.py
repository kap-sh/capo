"""Generated from Smithy shape ``com.amazonaws.route53#GetTrafficPolicyInstanceCountRequest``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement


class GetTrafficPolicyInstanceCountRequest(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _serialize_xml(
    value: GetTrafficPolicyInstanceCountRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
