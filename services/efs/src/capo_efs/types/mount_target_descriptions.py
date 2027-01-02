"""Generated from Smithy shape ``com.amazonaws.efs#MountTargetDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_efs.types.mount_target_description

MountTargetDescriptions: TypeAlias = list[
    "capo_efs.types.mount_target_description.MountTargetDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MountTargetDescriptions:
    import capo_efs.types.mount_target_description

    out: MountTargetDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_efs.types.mount_target_description._deserialize_json(item))
    return out
