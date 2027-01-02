"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteFileSystemOpenZFSOption``."""

from typing import Literal, TypeAlias

DeleteFileSystemOpenZFSOption: TypeAlias = Literal[
    "DELETE_CHILD_VOLUMES_AND_SNAPSHOTS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteFileSystemOpenZFSOption) -> str:
    return value
