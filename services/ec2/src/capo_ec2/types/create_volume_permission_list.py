"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVolumePermissionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.create_volume_permission

CreateVolumePermissionList: TypeAlias = list[
    "capo_ec2.types.create_volume_permission.CreateVolumePermission"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVolumePermissionList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.create_volume_permission

        capo_ec2.types.create_volume_permission._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_ec2_query(el: Element) -> CreateVolumePermissionList:
    import capo_ec2.types.create_volume_permission

    out: CreateVolumePermissionList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.create_volume_permission._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> CreateVolumePermissionList:
    import capo_ec2.types.create_volume_permission

    out: CreateVolumePermissionList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.create_volume_permission._deserialize_ec2_query(child)
        )
    return out
