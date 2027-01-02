"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerFilterName``."""

from typing import Literal, TypeAlias

StorageVirtualMachinePeerFilterName: TypeAlias = Literal[
    "file-system-id",
    "storage-virtual-machine-id",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StorageVirtualMachinePeerFilterName) -> str:
    return value
