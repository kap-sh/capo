"""Generated from Smithy shape ``com.amazonaws.s3#ExpressionType``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

ExpressionType: TypeAlias = Literal["SQL",]


# --- restXml ser/de ---
def to_xml_text(value: ExpressionType) -> str:
    return value


def serialize_xml(value: ExpressionType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)
