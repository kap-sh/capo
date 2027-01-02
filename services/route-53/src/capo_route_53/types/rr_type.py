"""Generated from Smithy shape ``com.amazonaws.route53#RRType``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

RRType: TypeAlias = Literal[
    "SOA",
    "A",
    "TXT",
    "NS",
    "CNAME",
    "MX",
    "NAPTR",
    "PTR",
    "SRV",
    "SPF",
    "AAAA",
    "CAA",
    "DS",
    "TLSA",
    "SSHFP",
    "SVCB",
    "HTTPS",
]


# --- restXml ser/de ---
def _to_xml_text(value: RRType) -> str:
    return value


def _from_xml_text(text: str) -> RRType:
    return cast(RRType, text)


def _serialize_xml(value: RRType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> RRType:
    return _from_xml_text(el.text or "")
