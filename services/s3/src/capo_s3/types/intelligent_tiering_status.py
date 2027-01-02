"""Generated from Smithy shape ``com.amazonaws.s3#IntelligentTieringStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

IntelligentTieringStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: IntelligentTieringStatus) -> str:
    return value


def _from_xml_text(text: str) -> IntelligentTieringStatus:
    return cast(IntelligentTieringStatus, text)


def _serialize_xml(value: IntelligentTieringStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> IntelligentTieringStatus:
    return _from_xml_text(el.text or "")
