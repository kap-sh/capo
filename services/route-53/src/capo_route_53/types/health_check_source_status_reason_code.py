"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckSourceStatusReasonCode``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

HealthCheckSourceStatusReasonCode: TypeAlias = Literal[
    "INSUFFICIENT_SUBNET_IPS",
    "EC2_LIMIT_EXCEEDED",
    "INVALID_SUBNET",
    "INVALID_SECURITY_GROUP",
    "INVALID_CONFIGURATION",
    "SLR_MISSING_OR_NOT_ASSUMABLE",
    "INTERNAL_ERROR",
]


# --- restXml ser/de ---
def to_xml_text(value: HealthCheckSourceStatusReasonCode) -> str:
    return value


def from_xml_text(text: str) -> HealthCheckSourceStatusReasonCode:
    return cast(HealthCheckSourceStatusReasonCode, text)


def serialize_xml(
    value: HealthCheckSourceStatusReasonCode, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> HealthCheckSourceStatusReasonCode:
    return from_xml_text(el.text or "")
