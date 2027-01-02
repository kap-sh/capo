"""Generated from Smithy shape ``com.amazonaws.mailmanager#ImportJobStatus``."""

from typing import Literal, TypeAlias, cast

ImportJobStatus: TypeAlias = Literal[
    "CREATED",
    "PROCESSING",
    "COMPLETED",
    "FAILED",
    "STOPPED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ImportJobStatus:
    return cast(ImportJobStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ImportJobStatus:
    return cast(ImportJobStatus, data)
