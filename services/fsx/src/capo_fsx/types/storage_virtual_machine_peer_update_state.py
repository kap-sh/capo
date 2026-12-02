"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerUpdateState``."""

from typing import Literal, TypeAlias, cast

StorageVirtualMachinePeerUpdateState: TypeAlias = Literal[
    "PEERED",
    "REJECTED",
    "SUSPENDED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StorageVirtualMachinePeerUpdateState) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> StorageVirtualMachinePeerUpdateState:
    return cast(StorageVirtualMachinePeerUpdateState, data)
