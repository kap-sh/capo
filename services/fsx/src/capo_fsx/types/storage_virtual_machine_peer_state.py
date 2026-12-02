"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerState``."""

from typing import Literal, TypeAlias, cast

StorageVirtualMachinePeerState: TypeAlias = Literal[
    "PEERED",
    "REJECTED",
    "SUSPENDED",
    "INITIATED",
    "PENDING",
    "INITIALIZING",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StorageVirtualMachinePeerState) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> StorageVirtualMachinePeerState:
    return cast(StorageVirtualMachinePeerState, data)
