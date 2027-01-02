"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckType``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

HealthCheckType: TypeAlias = Literal[
    "HTTP",
    "HTTPS",
    "HTTP_STR_MATCH",
    "HTTPS_STR_MATCH",
    "TCP",
    "CALCULATED",
    "CLOUDWATCH_METRIC",
    "RECOVERY_CONTROL",
]


# --- restXml ser/de ---
def _to_xml_text(value: HealthCheckType) -> str:
    return value


def _from_xml_text(text: str) -> HealthCheckType:
    return cast(HealthCheckType, text)


def _serialize_xml(value: HealthCheckType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> HealthCheckType:
    return _from_xml_text(el.text or "")
