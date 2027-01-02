"""Generated from Smithy shape ``com.amazonaws.networkfirewall#AttachmentStatus``."""

from typing import Literal, TypeAlias, cast

AttachmentStatus: TypeAlias = Literal[
    "CREATING",
    "DELETING",
    "FAILED",
    "ERROR",
    "SCALING",
    "READY",
    "STANDBY",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> AttachmentStatus:
    return cast(AttachmentStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AttachmentStatus:
    return cast(AttachmentStatus, data)
