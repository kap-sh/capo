"""Generated from Smithy shape ``com.amazonaws.fsx#StorageVirtualMachinePeerApplication``."""

from typing import Literal, TypeAlias, cast

StorageVirtualMachinePeerApplication: TypeAlias = Literal[
    "SNAPMIRROR",
    "FILE_COPY",
    "LUN_COPY",
    "FLEXCACHE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StorageVirtualMachinePeerApplication) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> StorageVirtualMachinePeerApplication:
    return cast(StorageVirtualMachinePeerApplication, data)
