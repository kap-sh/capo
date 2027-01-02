"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateOpenZFSVolumeOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.update_open_zfs_volume_option

UpdateOpenZFSVolumeOptions: TypeAlias = list[
    "capo_fsx.types.update_open_zfs_volume_option.UpdateOpenZFSVolumeOption"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateOpenZFSVolumeOptions) -> list:
    import capo_fsx.types.update_open_zfs_volume_option

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.update_open_zfs_volume_option._serialize_aws_json_1_1(item)
        )
    return out
