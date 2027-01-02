"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVolumePermission``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.permission_group
    import capo_ec2.types.string


class CreateVolumePermission(TypedDict, closed=True):
    user_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account to be added or removed.</p>"""
    group: NotRequired["capo_ec2.types.permission_group.PermissionGroup"]
    """<p>The group to be added or removed. The possible value is <code>all</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVolumePermission, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "user_id" in value:
        pairs.append((f"{key_prefix}UserId", str(value["user_id"])))
    if "group" in value:
        import capo_ec2.types.permission_group

        capo_ec2.types.permission_group._serialize_ec2_query(
            value["group"], pairs, f"{key_prefix}Group"
        )


def _deserialize_ec2_query(el: Element) -> CreateVolumePermission:
    out: CreateVolumePermission = {}  # type: ignore[typeddict-item]
    child_user_id = el.find("userId")
    if child_user_id is not None:
        out["user_id"] = str(child_user_id.text or "")
    child_group = el.find("group")
    if child_group is not None:
        import capo_ec2.types.permission_group

        out["group"] = capo_ec2.types.permission_group._deserialize_ec2_query(
            child_group
        )
    return out
