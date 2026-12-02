"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerFilterName``."""

from typing import Literal, TypeAlias, cast

StorageVirtualMachinePeerFilterName: TypeAlias = Literal[
    "file-system-id",
    "storage-virtual-machine-id",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StorageVirtualMachinePeerFilterName) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> StorageVirtualMachinePeerFilterName:
    return cast(StorageVirtualMachinePeerFilterName, data)
