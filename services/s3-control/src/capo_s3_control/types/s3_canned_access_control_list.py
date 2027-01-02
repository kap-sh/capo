"""Generated from Smithy shape ``com.amazonaws.s3control#S3CannedAccessControlList``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

S3CannedAccessControlList: TypeAlias = Literal[
    "private",
    "public-read",
    "public-read-write",
    "aws-exec-read",
    "authenticated-read",
    "bucket-owner-read",
    "bucket-owner-full-control",
]


# --- restXml ser/de ---
def _to_xml_text(value: S3CannedAccessControlList) -> str:
    return value


def _from_xml_text(text: str) -> S3CannedAccessControlList:
    return cast(S3CannedAccessControlList, text)


def _serialize_xml(value: S3CannedAccessControlList, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> S3CannedAccessControlList:
    return _from_xml_text(el.text or "")
