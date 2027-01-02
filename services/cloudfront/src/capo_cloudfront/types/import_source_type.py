"""Generated from Smithy shape ``com.amazonaws.cloudfront#ImportSourceType``."""

from typing import Literal, TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

ImportSourceType: TypeAlias = Literal["S3",]


# --- restXml ser/de ---
def _to_xml_text(value: ImportSourceType) -> str:
    return value


def _serialize_xml(value: ImportSourceType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
