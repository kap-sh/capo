"""Generated from Smithy shape ``com.amazonaws.s3#JSONType``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

JSONType: TypeAlias = Literal[
    "DOCUMENT",
    "LINES",
]


# --- restXml ser/de ---
def _to_xml_text(value: JSONType) -> str:
    return value


def _serialize_xml(value: JSONType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
