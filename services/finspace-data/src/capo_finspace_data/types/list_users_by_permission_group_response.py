"""Generated from Smithy shape ``com.amazonaws.finspacedata#ListUsersByPermissionGroupResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.pagination_token
    import capo_finspace_data.types.user_by_permission_group_list


class ListUsersByPermissionGroupResponse(TypedDict, closed=True):
    users: NotRequired[
        "capo_finspace_data.types.user_by_permission_group_list.UserByPermissionGroupList"
    ]
    """<p>Lists details of all users in a specific permission group.</p>"""
    next_token: NotRequired["capo_finspace_data.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUsersByPermissionGroupResponse:
    out: ListUsersByPermissionGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("users") is not None:
        import capo_finspace_data.types.user_by_permission_group_list

        out["users"] = (
            capo_finspace_data.types.user_by_permission_group_list._deserialize_json(
                data["users"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListUsersByPermissionGroupResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "users" in value:
        import capo_finspace_data.types.user_by_permission_group_list

        out["users"] = (
            capo_finspace_data.types.user_by_permission_group_list._redact_sensitive(
                value["users"]
            )
        )
    return out
