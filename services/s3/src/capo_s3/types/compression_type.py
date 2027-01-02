"""Generated from Smithy shape ``com.amazonaws.s3#CompressionType``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

CompressionType: TypeAlias = Literal[
    "NONE",
    "GZIP",
    "BZIP2",
]


# --- restXml ser/de ---
def _to_xml_text(value: CompressionType) -> str:
    return value


def _serialize_xml(value: CompressionType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
