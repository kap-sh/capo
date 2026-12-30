"""Generated from Smithy shape ``com.amazonaws.cloudfront#DnsConfigurationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element

DnsConfigurationStatus: TypeAlias = Literal[
    "valid-configuration",
    "invalid-configuration",
    "unknown-configuration",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> DnsConfigurationStatus:
    return cast(DnsConfigurationStatus, text)


def deserialize_xml(el: Element) -> DnsConfigurationStatus:
    return from_xml_text(el.text or "")
