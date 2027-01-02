"""Generated from Smithy shape ``com.amazonaws.sagemaker#CompressionType``."""

from typing import Literal, TypeAlias, cast

CompressionType: TypeAlias = Literal[
    "None",
    "Gzip",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CompressionType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CompressionType:
    return cast(CompressionType, data)
