"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckSourceStatusReasonCode``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element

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
def _from_xml_text(text: str) -> HealthCheckSourceStatusReasonCode:
    return cast(HealthCheckSourceStatusReasonCode, text)


def _deserialize_xml(el: Element) -> HealthCheckSourceStatusReasonCode:
    return _from_xml_text(el.text or "")
