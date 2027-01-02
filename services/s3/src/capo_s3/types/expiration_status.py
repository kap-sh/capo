"""Generated from Smithy shape ``com.amazonaws.s3#ExpirationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

ExpirationStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: ExpirationStatus) -> str:
    return value


def _from_xml_text(text: str) -> ExpirationStatus:
    return cast(ExpirationStatus, text)


def _serialize_xml(value: ExpirationStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ExpirationStatus:
    return _from_xml_text(el.text or "")
