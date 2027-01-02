"""Generated from Smithy shape ``com.amazonaws.s3#MetadataDirective``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

MetadataDirective: TypeAlias = Literal[
    "COPY",
    "REPLACE",
]


# --- restXml ser/de ---
def _to_xml_text(value: MetadataDirective) -> str:
    return value


def _serialize_xml(value: MetadataDirective, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
