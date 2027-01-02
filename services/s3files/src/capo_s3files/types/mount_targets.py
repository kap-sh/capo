"""Generated from Smithy shape ``com.amazonaws.s3files#MountTargets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3files.types.list_mount_targets_description

MountTargets: TypeAlias = list[
    "capo_s3files.types.list_mount_targets_description.ListMountTargetsDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MountTargets:
    import capo_s3files.types.list_mount_targets_description

    out: MountTargets = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_s3files.types.list_mount_targets_description._deserialize_json(item)
        )
    return out
