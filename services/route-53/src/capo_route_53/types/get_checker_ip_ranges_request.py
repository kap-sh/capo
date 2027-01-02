"""Generated from Smithy shape ``com.amazonaws.route53#GetCheckerIpRangesRequest``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement


class GetCheckerIpRangesRequest(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _serialize_xml(value: GetCheckerIpRangesRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)
