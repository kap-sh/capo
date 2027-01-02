"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVolumePermissionModifications``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.create_volume_permission_list


class CreateVolumePermissionModifications(TypedDict, closed=True):
    add: NotRequired[
        "capo_ec2.types.create_volume_permission_list.CreateVolumePermissionList"
    ]
    """<p>Adds the specified Amazon Web Services account ID or group to the list.</p>"""
    remove: NotRequired[
        "capo_ec2.types.create_volume_permission_list.CreateVolumePermissionList"
    ]
    """<p>Removes the specified Amazon Web Services account ID or group from the list.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVolumePermissionModifications,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "add" in value:
        import capo_ec2.types.create_volume_permission_list

        capo_ec2.types.create_volume_permission_list._serialize_ec2_query(
            value["add"], pairs, f"{key_prefix}Add"
        )
    if "remove" in value:
        import capo_ec2.types.create_volume_permission_list

        capo_ec2.types.create_volume_permission_list._serialize_ec2_query(
            value["remove"], pairs, f"{key_prefix}Remove"
        )
