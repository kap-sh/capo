"""Generated from Smithy shape ``com.amazonaws.finspacedata#ListPermissionGroupsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.pagination_token
    import capo_finspace_data.types.permission_group_list


class ListPermissionGroupsResponse(TypedDict, closed=True):
    permission_groups: NotRequired[
        "capo_finspace_data.types.permission_group_list.PermissionGroupList"
    ]
    """<p>A list of all the permission groups.</p>"""
    next_token: NotRequired["capo_finspace_data.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPermissionGroupsResponse:
    out: ListPermissionGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("permissionGroups") is not None:
        import capo_finspace_data.types.permission_group_list

        out["permission_groups"] = (
            capo_finspace_data.types.permission_group_list._deserialize_json(
                data["permissionGroups"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListPermissionGroupsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "permission_groups" in value:
        import capo_finspace_data.types.permission_group_list

        out["permission_groups"] = (
            capo_finspace_data.types.permission_group_list._redact_sensitive(
                value["permission_groups"]
            )
        )
    return out
