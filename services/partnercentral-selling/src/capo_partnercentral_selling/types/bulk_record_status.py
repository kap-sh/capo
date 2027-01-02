"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BulkRecordStatus``."""

from typing import Literal, TypeAlias, cast

"""Outcome status for a single record in a bulk job."""
BulkRecordStatus: TypeAlias = Literal[
    "SUCCEEDED",
    "FAILED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BulkRecordStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> BulkRecordStatus:
    return cast(BulkRecordStatus, data)
