"""Generated from Smithy shape ``com.amazonaws.s3#BucketCannedACL``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

BucketCannedACL: TypeAlias = Literal[
    "private",
    "public-read",
    "public-read-write",
    "authenticated-read",
]


# --- restXml ser/de ---
def to_xml_text(value: BucketCannedACL) -> str:
    return value


def serialize_xml(value: BucketCannedACL, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)
