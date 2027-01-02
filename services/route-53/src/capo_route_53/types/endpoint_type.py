"""Generated from Smithy shape ``com.amazonaws.route53#EndpointType``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

EndpointType: TypeAlias = Literal[
    "PUBLIC",
    "PRIVATE",
]


# --- restXml ser/de ---
def _to_xml_text(value: EndpointType) -> str:
    return value


def _from_xml_text(text: str) -> EndpointType:
    return cast(EndpointType, text)


def _serialize_xml(value: EndpointType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> EndpointType:
    return _from_xml_text(el.text or "")
