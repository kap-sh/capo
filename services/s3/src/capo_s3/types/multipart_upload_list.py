"""Generated from Smithy shape ``com.amazonaws.s3#MultipartUploadList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.multipart_upload

MultipartUploadList: TypeAlias = list["capo_s3.types.multipart_upload.MultipartUpload"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> MultipartUploadList:
    import capo_s3.types.multipart_upload

    out: MultipartUploadList = []
    for child in el.findall("member"):
        out.append(capo_s3.types.multipart_upload._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> MultipartUploadList:
    import capo_s3.types.multipart_upload

    out: MultipartUploadList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.multipart_upload._deserialize_xml(child))
    return out
