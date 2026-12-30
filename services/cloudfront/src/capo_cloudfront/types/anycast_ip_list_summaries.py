"""Generated from Smithy shape ``com.amazonaws.cloudfront#AnycastIpListSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.anycast_ip_list_summary

AnycastIpListSummaries: TypeAlias = list[
    "capo_cloudfront.types.anycast_ip_list_summary.AnycastIpListSummary"
]


# --- restXml ser/de ---
def deserialize_xml(el: Element) -> AnycastIpListSummaries:
    import capo_cloudfront.types.anycast_ip_list_summary

    out: AnycastIpListSummaries = []
    for child in el.findall("AnycastIpListSummary"):
        out.append(capo_cloudfront.types.anycast_ip_list_summary.deserialize_xml(child))
    return out


def deserialize_xml_flat(parent: Element, tag: str) -> AnycastIpListSummaries:
    import capo_cloudfront.types.anycast_ip_list_summary

    out: AnycastIpListSummaries = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.anycast_ip_list_summary.deserialize_xml(child))
    return out
