"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#CompressionOption``."""

from typing import Literal, TypeAlias, cast

CompressionOption: TypeAlias = Literal[
    "GZIP",
    "PARQUET",
    "ZIP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CompressionOption) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CompressionOption:
    return cast(CompressionOption, data)
