"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteOpenZFSVolumeOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.delete_open_zfs_volume_option

DeleteOpenZFSVolumeOptions: TypeAlias = list[
    "capo_fsx.types.delete_open_zfs_volume_option.DeleteOpenZFSVolumeOption"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteOpenZFSVolumeOptions) -> list:
    import capo_fsx.types.delete_open_zfs_volume_option

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.delete_open_zfs_volume_option._serialize_aws_json_1_1(item)
        )
    return out
