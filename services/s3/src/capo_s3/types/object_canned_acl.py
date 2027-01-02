"""Generated from Smithy shape ``com.amazonaws.s3#ObjectCannedACL``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

ObjectCannedACL: TypeAlias = Literal[
    "private",
    "public-read",
    "public-read-write",
    "authenticated-read",
    "aws-exec-read",
    "bucket-owner-read",
    "bucket-owner-full-control",
]


# --- restXml ser/de ---
def _to_xml_text(value: ObjectCannedACL) -> str:
    return value


def _serialize_xml(value: ObjectCannedACL, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
