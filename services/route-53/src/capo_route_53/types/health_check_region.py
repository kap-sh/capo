"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckRegion``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

HealthCheckRegion: TypeAlias = Literal[
    "us-east-1",
    "us-west-1",
    "us-west-2",
    "eu-west-1",
    "ap-southeast-1",
    "ap-southeast-2",
    "ap-northeast-1",
    "sa-east-1",
]


# --- restXml ser/de ---
def _to_xml_text(value: HealthCheckRegion) -> str:
    return value


def _from_xml_text(text: str) -> HealthCheckRegion:
    return cast(HealthCheckRegion, text)


def _serialize_xml(value: HealthCheckRegion, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> HealthCheckRegion:
    return _from_xml_text(el.text or "")
