"""Generated from Smithy shape ``com.amazonaws.fsx#RestoreOpenZFSVolumeOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.restore_open_zfs_volume_option

RestoreOpenZFSVolumeOptions: TypeAlias = list[
    "capo_fsx.types.restore_open_zfs_volume_option.RestoreOpenZFSVolumeOption"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RestoreOpenZFSVolumeOptions) -> list:
    import capo_fsx.types.restore_open_zfs_volume_option

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.restore_open_zfs_volume_option._serialize_aws_json_1_1(item)
        )
    return out
