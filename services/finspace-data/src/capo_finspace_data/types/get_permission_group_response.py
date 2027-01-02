"""Generated from Smithy shape ``com.amazonaws.finspacedata#GetPermissionGroupResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.permission_group


class GetPermissionGroupResponse(TypedDict, closed=True):
    permission_group: NotRequired[
        "capo_finspace_data.types.permission_group.PermissionGroup"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPermissionGroupResponse:
    out: GetPermissionGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("permissionGroup") is not None:
        import capo_finspace_data.types.permission_group

        out["permission_group"] = (
            capo_finspace_data.types.permission_group._deserialize_json(
                data["permissionGroup"]
            )
        )
    return out


def _redact_sensitive(value: GetPermissionGroupResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "permission_group" in value:
        import capo_finspace_data.types.permission_group

        out["permission_group"] = (
            capo_finspace_data.types.permission_group._redact_sensitive(
                value["permission_group"]
            )
        )
    return out
