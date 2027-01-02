"""Generated from Smithy shape ``com.amazonaws.ec2#LoadPermissionModifications``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.load_permission_list_request


class LoadPermissionModifications(TypedDict, closed=True):
    add: NotRequired[
        "capo_ec2.types.load_permission_list_request.LoadPermissionListRequest"
    ]
    """<p>The load permissions to add.</p>"""
    remove: NotRequired[
        "capo_ec2.types.load_permission_list_request.LoadPermissionListRequest"
    ]
    """<p>The load permissions to remove.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LoadPermissionModifications, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "add" in value:
        import capo_ec2.types.load_permission_list_request

        capo_ec2.types.load_permission_list_request._serialize_ec2_query(
            value["add"], pairs, f"{key_prefix}Add"
        )
    if "remove" in value:
        import capo_ec2.types.load_permission_list_request

        capo_ec2.types.load_permission_list_request._serialize_ec2_query(
            value["remove"], pairs, f"{key_prefix}Remove"
        )
