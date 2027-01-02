"""Generated from Smithy shape ``com.amazonaws.s3#ExpirationState``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

ExpirationState: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restXml ser/de ---
def _to_xml_text(value: ExpirationState) -> str:
    return value


def _from_xml_text(text: str) -> ExpirationState:
    return cast(ExpirationState, text)


def _serialize_xml(value: ExpirationState, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ExpirationState:
    return _from_xml_text(el.text or "")
