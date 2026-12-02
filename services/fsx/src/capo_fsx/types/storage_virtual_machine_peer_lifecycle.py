"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerLifecycle``."""

from typing import Literal, TypeAlias, cast

StorageVirtualMachinePeerLifecycle: TypeAlias = Literal[
    "CREATING",
    "CREATED",
    "DELETING",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StorageVirtualMachinePeerLifecycle) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> StorageVirtualMachinePeerLifecycle:
    return cast(StorageVirtualMachinePeerLifecycle, data)
