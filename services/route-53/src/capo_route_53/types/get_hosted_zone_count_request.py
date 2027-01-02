"""Generated from Smithy shape ``com.amazonaws.route53#GetHostedZoneCountRequest``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement


class GetHostedZoneCountRequest(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _serialize_xml(value: GetHostedZoneCountRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)
