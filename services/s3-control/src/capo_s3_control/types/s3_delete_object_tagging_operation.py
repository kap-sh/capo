"""Generated from Smithy shape ``com.amazonaws.s3control#S3DeleteObjectTaggingOperation``."""

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement


class S3DeleteObjectTaggingOperation(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _serialize_xml(
    value: S3DeleteObjectTaggingOperation, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def _deserialize_xml(el: Element) -> S3DeleteObjectTaggingOperation:
    out: S3DeleteObjectTaggingOperation = {}  # type: ignore[typeddict-item]
    return out
