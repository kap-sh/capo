"""Generated from Smithy shape ``com.amazonaws.s3#RestoreRequestType``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

RestoreRequestType: TypeAlias = Literal["SELECT",]


# --- restXml ser/de ---
def _to_xml_text(value: RestoreRequestType) -> str:
    return value


def _serialize_xml(value: RestoreRequestType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
