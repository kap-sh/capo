"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BulkJobStatus``."""

from typing import Literal, TypeAlias, cast

"""Lifecycle status of a bulk job."""
BulkJobStatus: TypeAlias = Literal[
    "SUBMITTED",
    "IN_PROGRESS",
    "COMPLETED",
    "FAILED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BulkJobStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> BulkJobStatus:
    return cast(BulkJobStatus, data)
