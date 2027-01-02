"""Generated from Smithy shape ``com.amazonaws.route53#CidrBlockSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.cidr_block_summary

CidrBlockSummaries: TypeAlias = list[
    "capo_route_53.types.cidr_block_summary.CidrBlockSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CidrBlockSummaries:
    import capo_route_53.types.cidr_block_summary

    out: CidrBlockSummaries = []
    for child in el.findall("member"):
        out.append(capo_route_53.types.cidr_block_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> CidrBlockSummaries:
    import capo_route_53.types.cidr_block_summary

    out: CidrBlockSummaries = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.cidr_block_summary._deserialize_xml(child))
    return out
