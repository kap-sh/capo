"""Generated from Smithy shape ``com.amazonaws.s3#MultipartUploadStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element

MultipartUploadStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETED",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> MultipartUploadStatus:
    return cast(MultipartUploadStatus, text)


def _deserialize_xml(el: Element) -> MultipartUploadStatus:
    return _from_xml_text(el.text or "")
