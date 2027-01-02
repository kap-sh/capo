"""Generated from Smithy shape ``com.amazonaws.ec2#LoadPermissionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.permission_group
    import capo_ec2.types.string


class LoadPermissionRequest(TypedDict, closed=True):
    group: NotRequired["capo_ec2.types.permission_group.PermissionGroup"]
    """<p>The name of the group.</p>"""
    user_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LoadPermissionRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "group" in value:
        import capo_ec2.types.permission_group

        capo_ec2.types.permission_group._serialize_ec2_query(
            value["group"], pairs, f"{key_prefix}Group"
        )
    if "user_id" in value:
        pairs.append((f"{key_prefix}UserId", str(value["user_id"])))
