"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerMountPointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.container_mount_point

ContainerMountPointList: TypeAlias = list[
    "capo_gamelift.types.container_mount_point.ContainerMountPoint"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContainerMountPointList) -> list:
    import capo_gamelift.types.container_mount_point

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.container_mount_point._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ContainerMountPointList:
    import capo_gamelift.types.container_mount_point

    out: ContainerMountPointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.container_mount_point._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainerMountPointList) -> list:
    import capo_gamelift.types.container_mount_point

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.container_mount_point._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ContainerMountPointList:
    import capo_gamelift.types.container_mount_point

    out: ContainerMountPointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.container_mount_point._deserialize_cbor(item))
    return out
