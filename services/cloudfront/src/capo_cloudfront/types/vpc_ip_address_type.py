"""Generated from Smithy shape ``com.amazonaws.cloudfront#VpcIpAddressType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

"""IP address type supported for VPC Origins. IPv6-only is not supported for VPC Origins."""
VpcIpAddressType: TypeAlias = Literal[
    "ipv4",
    "dualstack",
]


# --- restXml ser/de ---
def _to_xml_text(value: VpcIpAddressType) -> str:
    return value


def _from_xml_text(text: str) -> VpcIpAddressType:
    return cast(VpcIpAddressType, text)


def _serialize_xml(value: VpcIpAddressType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> VpcIpAddressType:
    return _from_xml_text(el.text or "")
