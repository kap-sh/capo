"""Generated from Smithy shape ``com.amazonaws.batch#MountPoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.mount_point

MountPoints: TypeAlias = list["capo_batch.types.mount_point.MountPoint"]


# --- restJson1 ser/de ---
def _serialize_json(value: MountPoints) -> list:
    import capo_batch.types.mount_point

    out: list = []
    for item in value:
        out.append(capo_batch.types.mount_point._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MountPoints:
    import capo_batch.types.mount_point

    out: MountPoints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.mount_point._deserialize_json(item))
    return out
