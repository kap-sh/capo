"""Generated from Smithy shape ``com.amazonaws.fsx#VolumeFilterName``."""

from typing import Literal, TypeAlias

VolumeFilterName: TypeAlias = Literal[
    "file-system-id",
    "storage-virtual-machine-id",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VolumeFilterName) -> str:
    return value
