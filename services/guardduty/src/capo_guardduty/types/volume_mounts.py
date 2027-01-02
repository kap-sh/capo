"""Generated from Smithy shape ``com.amazonaws.guardduty#VolumeMounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.volume_mount

VolumeMounts: TypeAlias = list["capo_guardduty.types.volume_mount.VolumeMount"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VolumeMounts:
    import capo_guardduty.types.volume_mount

    out: VolumeMounts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.volume_mount._deserialize_json(item))
    return out
