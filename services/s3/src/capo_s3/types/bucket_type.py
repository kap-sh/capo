"""Generated from Smithy shape ``com.amazonaws.s3#BucketType``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

BucketType: TypeAlias = Literal["Directory",]


# --- restXml ser/de ---
def to_xml_text(value: BucketType) -> str:
    return value


def serialize_xml(value: BucketType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)
