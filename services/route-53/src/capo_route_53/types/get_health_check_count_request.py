"""Generated from Smithy shape ``com.amazonaws.route53#GetHealthCheckCountRequest``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement


class GetHealthCheckCountRequest(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _serialize_xml(
    value: GetHealthCheckCountRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
