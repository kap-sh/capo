"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#JobStatus``."""

from typing import Literal, TypeAlias, cast

JobStatus: TypeAlias = Literal[
    "SUBMITTED",
    "IN_PROGRESS",
    "COMPLETED",
    "PARTIAL_SUCCESS",
    "FAILED",
    "STOP_REQUESTED",
    "STOPPED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: JobStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> JobStatus:
    return cast(JobStatus, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: JobStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> JobStatus:
    return cast(JobStatus, data)
