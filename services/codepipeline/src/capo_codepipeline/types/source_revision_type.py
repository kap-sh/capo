"""Generated from Smithy shape ``com.amazonaws.codepipeline#SourceRevisionType``."""

from typing import Literal, TypeAlias

SourceRevisionType: TypeAlias = Literal[
    "COMMIT_ID",
    "IMAGE_DIGEST",
    "S3_OBJECT_VERSION_ID",
    "S3_OBJECT_KEY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SourceRevisionType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SourceRevisionType) -> str:
    return value
