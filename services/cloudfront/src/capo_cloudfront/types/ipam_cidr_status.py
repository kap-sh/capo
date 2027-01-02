"""Generated from Smithy shape ``com.amazonaws.cloudfront#IpamCidrStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

IpamCidrStatus: TypeAlias = Literal[
    "provisioned",
    "failed-provision",
    "provisioning",
    "deprovisioned",
    "failed-deprovision",
    "deprovisioning",
    "advertised",
    "failed-advertise",
    "advertising",
    "withdrawn",
    "failed-withdraw",
    "withdrawing",
]


# --- restXml ser/de ---
def _to_xml_text(value: IpamCidrStatus) -> str:
    return value


def _from_xml_text(text: str) -> IpamCidrStatus:
    return cast(IpamCidrStatus, text)


def _serialize_xml(value: IpamCidrStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> IpamCidrStatus:
    return _from_xml_text(el.text or "")
