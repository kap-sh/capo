"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BulkFileFormat``."""

from typing import Literal, TypeAlias, cast

"""File format for bulk input and report files."""
BulkFileFormat: TypeAlias = Literal["CSV",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BulkFileFormat) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> BulkFileFormat:
    return cast(BulkFileFormat, data)
