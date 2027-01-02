"""Generated from Smithy shape ``com.amazonaws.s3control#ComputeObjectChecksumType``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

ComputeObjectChecksumType: TypeAlias = Literal[
    "FULL_OBJECT",
    "COMPOSITE",
]


# --- restXml ser/de ---
def _to_xml_text(value: ComputeObjectChecksumType) -> str:
    return value


def _from_xml_text(text: str) -> ComputeObjectChecksumType:
    return cast(ComputeObjectChecksumType, text)


def _serialize_xml(value: ComputeObjectChecksumType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ComputeObjectChecksumType:
    return _from_xml_text(el.text or "")
