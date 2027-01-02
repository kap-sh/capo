"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetEffectivePermissionsForPathResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.principal_resource_permissions_list
    import capo_lakeformation.types.token


class GetEffectivePermissionsForPathResponse(TypedDict, closed=True):
    permissions: NotRequired[
        "capo_lakeformation.types.principal_resource_permissions_list.PrincipalResourcePermissionsList"
    ]
    """<p>A list of the permissions for the specified table or database resource located at the path in Amazon S3.</p>"""
    next_token: NotRequired["capo_lakeformation.types.token.Token"]
    """<p>A continuation token, if this is not the first call to retrieve this list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEffectivePermissionsForPathResponse:
    out: GetEffectivePermissionsForPathResponse = {}  # type: ignore[typeddict-item]
    if data.get("Permissions") is not None:
        import capo_lakeformation.types.principal_resource_permissions_list

        out["permissions"] = (
            capo_lakeformation.types.principal_resource_permissions_list._deserialize_json(
                data["Permissions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
