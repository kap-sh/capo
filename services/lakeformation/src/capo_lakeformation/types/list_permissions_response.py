"""Generated from Smithy shape ``com.amazonaws.lakeformation#ListPermissionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.principal_resource_permissions_list
    import capo_lakeformation.types.token


class ListPermissionsResponse(TypedDict, closed=True):
    principal_resource_permissions: NotRequired[
        "capo_lakeformation.types.principal_resource_permissions_list.PrincipalResourcePermissionsList"
    ]
    """<p>A list of principals and their permissions on the resource for the specified principal and resource types.</p>"""
    next_token: NotRequired["capo_lakeformation.types.token.Token"]
    """<p>A continuation token, if this is not the first call to retrieve this list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPermissionsResponse:
    out: ListPermissionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PrincipalResourcePermissions") is not None:
        import capo_lakeformation.types.principal_resource_permissions_list

        out["principal_resource_permissions"] = (
            capo_lakeformation.types.principal_resource_permissions_list._deserialize_json(
                data["PrincipalResourcePermissions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
