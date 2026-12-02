"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckSourceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

HealthCheckSourceStatus: TypeAlias = Literal[
    "CREATE_PENDING",
    "CREATE_IN_PROGRESS",
    "CREATE_COMPLETED",
    "CREATE_FAILED",
    "DELETE_PENDING",
    "DELETE_IN_PROGRESS",
    "DELETE_COMPLETED",
    "DELETE_FAILED",
]


# --- restXml ser/de ---
def to_xml_text(value: HealthCheckSourceStatus) -> str:
    return value


def from_xml_text(text: str) -> HealthCheckSourceStatus:
    return cast(HealthCheckSourceStatus, text)


def serialize_xml(value: HealthCheckSourceStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> HealthCheckSourceStatus:
    return from_xml_text(el.text or "")
