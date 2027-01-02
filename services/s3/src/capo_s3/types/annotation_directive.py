"""Generated from Smithy shape ``com.amazonaws.s3#AnnotationDirective``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

AnnotationDirective: TypeAlias = Literal[
    "COPY",
    "EXCLUDE",
]


# --- restXml ser/de ---
def _to_xml_text(value: AnnotationDirective) -> str:
    return value


def _serialize_xml(value: AnnotationDirective, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
