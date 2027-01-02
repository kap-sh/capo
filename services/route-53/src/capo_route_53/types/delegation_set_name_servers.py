"""Generated from Smithy shape ``com.amazonaws.route53#DelegationSetNameServers``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.dns_name

DelegationSetNameServers: TypeAlias = list["capo_route_53.types.dns_name.DNSName"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DelegationSetNameServers:
    out: DelegationSetNameServers = []
    for child in el.findall("NameServer"):
        out.append(str(child.text or ""))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DelegationSetNameServers:
    out: DelegationSetNameServers = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
