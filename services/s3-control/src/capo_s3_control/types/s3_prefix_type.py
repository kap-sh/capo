"""Generated from Smithy shape ``com.amazonaws.s3control#S3PrefixType``."""

from typing import Literal, TypeAlias

from capo_s3_control._protocol.xml import Element, SubElement

S3PrefixType: TypeAlias = Literal["Object",]


# --- restXml ser/de ---
def _to_xml_text(value: S3PrefixType) -> str:
    return value


def _serialize_xml(value: S3PrefixType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
