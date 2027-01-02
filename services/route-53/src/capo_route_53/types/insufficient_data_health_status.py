"""Generated from Smithy shape ``com.amazonaws.route53#InsufficientDataHealthStatus``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

InsufficientDataHealthStatus: TypeAlias = Literal[
    "Healthy",
    "Unhealthy",
    "LastKnownStatus",
]


# --- restXml ser/de ---
def _to_xml_text(value: InsufficientDataHealthStatus) -> str:
    return value


def _from_xml_text(text: str) -> InsufficientDataHealthStatus:
    return cast(InsufficientDataHealthStatus, text)


def _serialize_xml(
    value: InsufficientDataHealthStatus, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> InsufficientDataHealthStatus:
    return _from_xml_text(el.text or "")
