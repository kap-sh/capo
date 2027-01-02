"""Generated from Smithy shape ``com.amazonaws.s3#IntelligentTieringAccessTier``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

IntelligentTieringAccessTier: TypeAlias = Literal[
    "ARCHIVE_ACCESS",
    "DEEP_ARCHIVE_ACCESS",
]


# --- restXml ser/de ---
def _to_xml_text(value: IntelligentTieringAccessTier) -> str:
    return value


def _from_xml_text(text: str) -> IntelligentTieringAccessTier:
    return cast(IntelligentTieringAccessTier, text)


def _serialize_xml(
    value: IntelligentTieringAccessTier, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> IntelligentTieringAccessTier:
    return _from_xml_text(el.text or "")
