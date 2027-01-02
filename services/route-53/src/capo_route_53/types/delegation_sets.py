"""Generated from Smithy shape ``com.amazonaws.route53#DelegationSets``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.delegation_set

DelegationSets: TypeAlias = list["capo_route_53.types.delegation_set.DelegationSet"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DelegationSets:
    import capo_route_53.types.delegation_set

    out: DelegationSets = []
    for child in el.findall("DelegationSet"):
        out.append(capo_route_53.types.delegation_set._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DelegationSets:
    import capo_route_53.types.delegation_set

    out: DelegationSets = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.delegation_set._deserialize_xml(child))
    return out
