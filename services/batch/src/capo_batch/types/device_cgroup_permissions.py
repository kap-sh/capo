"""Generated from Smithy shape ``com.amazonaws.batch#DeviceCgroupPermissions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.device_cgroup_permission

DeviceCgroupPermissions: TypeAlias = list[
    "capo_batch.types.device_cgroup_permission.DeviceCgroupPermission"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeviceCgroupPermissions) -> list:
    import capo_batch.types.device_cgroup_permission

    out: list = []
    for item in value:
        out.append(capo_batch.types.device_cgroup_permission._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DeviceCgroupPermissions:
    import capo_batch.types.device_cgroup_permission

    out: DeviceCgroupPermissions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.device_cgroup_permission._deserialize_json(item))
    return out
