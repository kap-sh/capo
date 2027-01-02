"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachineFilterName``."""

from typing import Literal, TypeAlias

StorageVirtualMachineFilterName: TypeAlias = Literal["file-system-id",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StorageVirtualMachineFilterName) -> str:
    return value
