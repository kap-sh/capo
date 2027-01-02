"""Generated from Smithy shape ``com.amazonaws.route53#CheckerIpRanges``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.ip_address_cidr

CheckerIpRanges: TypeAlias = list["capo_route_53.types.ip_address_cidr.IPAddressCidr"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CheckerIpRanges:
    out: CheckerIpRanges = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> CheckerIpRanges:
    out: CheckerIpRanges = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
