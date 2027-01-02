"""Generated from Smithy shape ``com.amazonaws.s3#ObjectAttributes``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

ObjectAttributes: TypeAlias = Literal[
    "ETag",
    "Checksum",
    "ObjectParts",
    "StorageClass",
    "ObjectSize",
]


# --- restXml ser/de ---
def _to_xml_text(value: ObjectAttributes) -> str:
    return value


def _serialize_xml(value: ObjectAttributes, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
