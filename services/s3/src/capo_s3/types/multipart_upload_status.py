"""Generated from Smithy shape ``com.amazonaws.s3#MultipartUploadStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

MultipartUploadStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETED",
]


# --- restXml ser/de ---
def to_xml_text(value: MultipartUploadStatus) -> str:
    return value


def from_xml_text(text: str) -> MultipartUploadStatus:
    return cast(MultipartUploadStatus, text)


def serialize_xml(value: MultipartUploadStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> MultipartUploadStatus:
    return from_xml_text(el.text or "")
