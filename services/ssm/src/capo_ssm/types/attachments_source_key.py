"""Generated from Smithy shape ``com.amazonaws.ssm#AttachmentsSourceKey``."""

from typing import Literal, TypeAlias

AttachmentsSourceKey: TypeAlias = Literal[
    "SourceUrl",
    "S3FileUrl",
    "AttachmentReference",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AttachmentsSourceKey) -> str:
    return value
