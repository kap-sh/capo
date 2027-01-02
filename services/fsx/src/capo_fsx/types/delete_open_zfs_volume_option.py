"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteOpenZFSVolumeOption``."""

from typing import Literal, TypeAlias

DeleteOpenZFSVolumeOption: TypeAlias = Literal["DELETE_CHILD_VOLUMES_AND_SNAPSHOTS",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteOpenZFSVolumeOption) -> str:
    return value
