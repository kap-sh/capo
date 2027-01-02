"""Generated from Smithy shape ``com.amazonaws.s3control#OperationName``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element

OperationName: TypeAlias = Literal[
    "LambdaInvoke",
    "S3PutObjectCopy",
    "S3PutObjectAcl",
    "S3PutObjectTagging",
    "S3DeleteObjectTagging",
    "S3InitiateRestoreObject",
    "S3PutObjectLegalHold",
    "S3PutObjectRetention",
    "S3ReplicateObject",
    "S3ComputeObjectChecksum",
    "S3UpdateObjectEncryption",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> OperationName:
    return cast(OperationName, text)


def _deserialize_xml(el: Element) -> OperationName:
    return _from_xml_text(el.text or "")
