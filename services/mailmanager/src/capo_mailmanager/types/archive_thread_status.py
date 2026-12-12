"""Generated from Smithy shape ``com.amazonaws.mailmanager#ArchiveThreadStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether a thread holds every archived message of the conversation."""
ArchiveThreadStatus: TypeAlias = Literal[
    "COMPLETE",
    "TRUNCATED",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ArchiveThreadStatus) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> ArchiveThreadStatus:
    return cast(ArchiveThreadStatus, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ArchiveThreadStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ArchiveThreadStatus:
    return cast(ArchiveThreadStatus, data)
