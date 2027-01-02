"""Generated from Smithy shape ``com.amazonaws.s3#FileHeaderInfo``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

FileHeaderInfo: TypeAlias = Literal[
    "USE",
    "IGNORE",
    "NONE",
]


# --- restXml ser/de ---
def _to_xml_text(value: FileHeaderInfo) -> str:
    return value


def _serialize_xml(value: FileHeaderInfo, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
