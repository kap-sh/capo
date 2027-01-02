"""Generated from Smithy shape ``com.amazonaws.ecs#DeviceCgroupPermissions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.device_cgroup_permission

DeviceCgroupPermissions: TypeAlias = list[
    "capo_ecs.types.device_cgroup_permission.DeviceCgroupPermission"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeviceCgroupPermissions) -> list:
    import capo_ecs.types.device_cgroup_permission

    out: list = []
    for item in value:
        out.append(
            capo_ecs.types.device_cgroup_permission._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> DeviceCgroupPermissions:
    import capo_ecs.types.device_cgroup_permission

    out: DeviceCgroupPermissions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.device_cgroup_permission._deserialize_aws_json_1_1(item)
        )
    return out
