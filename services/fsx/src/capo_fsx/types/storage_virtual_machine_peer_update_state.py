"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerUpdateState``."""

from typing import Literal, TypeAlias

StorageVirtualMachinePeerUpdateState: TypeAlias = Literal[
    "PEERED",
    "REJECTED",
    "SUSPENDED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StorageVirtualMachinePeerUpdateState) -> str:
    return value
