"""Generated from Smithy shape ``com.amazonaws.s3control#BucketCannedACL``."""

from typing import Literal, TypeAlias

from capo_s3_control._protocol.xml import Element, SubElement

BucketCannedACL: TypeAlias = Literal[
    "private",
    "public-read",
    "public-read-write",
    "authenticated-read",
]


# --- restXml ser/de ---
def _to_xml_text(value: BucketCannedACL) -> str:
    return value


def _serialize_xml(value: BucketCannedACL, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
