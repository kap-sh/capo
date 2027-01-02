"""Generated from Smithy shape ``com.amazonaws.cloudfront#DnsConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.dns_configuration

DnsConfigurationList: TypeAlias = list[
    "capo_cloudfront.types.dns_configuration.DnsConfiguration"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DnsConfigurationList:
    import capo_cloudfront.types.dns_configuration

    out: DnsConfigurationList = []
    for child in el.findall("DnsConfiguration"):
        out.append(capo_cloudfront.types.dns_configuration._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DnsConfigurationList:
    import capo_cloudfront.types.dns_configuration

    out: DnsConfigurationList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.dns_configuration._deserialize_xml(child))
    return out
