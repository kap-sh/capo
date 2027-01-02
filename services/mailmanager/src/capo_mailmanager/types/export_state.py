"""Generated from Smithy shape ``com.amazonaws.mailmanager#ExportState``."""

from typing import Literal, TypeAlias, cast

ExportState: TypeAlias = Literal[
    "QUEUED",
    "PREPROCESSING",
    "PROCESSING",
    "COMPLETED",
    "FAILED",
    "CANCELLED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ExportState:
    return cast(ExportState, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ExportState:
    return cast(ExportState, data)
