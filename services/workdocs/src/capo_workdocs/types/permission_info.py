"""Generated from Smithy shape ``com.amazonaws.workdocs#PermissionInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.role_permission_type
    import capo_workdocs.types.role_type


class PermissionInfo(TypedDict, closed=True):
    role: NotRequired["capo_workdocs.types.role_type.RoleType"]
    """<p>The role of the user.</p>"""
    type: NotRequired["capo_workdocs.types.role_permission_type.RolePermissionType"]
    """<p>The type of permissions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PermissionInfo:
    out: PermissionInfo = {}  # type: ignore[typeddict-item]
    if data.get("Role") is not None:
        import capo_workdocs.types.role_type

        out["role"] = capo_workdocs.types.role_type._deserialize_json(data["Role"])
    if data.get("Type") is not None:
        import capo_workdocs.types.role_permission_type

        out["type"] = capo_workdocs.types.role_permission_type._deserialize_json(
            data["Type"]
        )
    return out
