"""Generated from Smithy shape ``com.amazonaws.cloudfront#IpAddressType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

IpAddressType: TypeAlias = Literal[
    "ipv4",
    "ipv6",
    "dualstack",
]


# --- restXml ser/de ---
def _to_xml_text(value: IpAddressType) -> str:
    return value


def _from_xml_text(text: str) -> IpAddressType:
    return cast(IpAddressType, text)


def _serialize_xml(value: IpAddressType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> IpAddressType:
    return _from_xml_text(el.text or "")
