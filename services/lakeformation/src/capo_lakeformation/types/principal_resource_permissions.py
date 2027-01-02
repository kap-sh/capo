"""Generated from Smithy shape ``com.amazonaws.lakeformation#PrincipalResourcePermissions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.condition
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.details_map
    import capo_lakeformation.types.last_modified_timestamp
    import capo_lakeformation.types.name_string
    import capo_lakeformation.types.permission_list
    import capo_lakeformation.types.resource


class PrincipalResourcePermissions(TypedDict, closed=True):
    principal: NotRequired[
        "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
    ]
    """<p>The Data Lake principal to be granted or revoked permissions.</p>"""
    resource: NotRequired["capo_lakeformation.types.resource.Resource"]
    """<p>The resource where permissions are to be granted or revoked.</p>"""
    condition: NotRequired["capo_lakeformation.types.condition.Condition"]
    """<p>A Lake Formation condition, which applies to permissions and opt-ins that contain an expression.</p>"""
    permissions: NotRequired["capo_lakeformation.types.permission_list.PermissionList"]
    """<p>The permissions to be granted or revoked on the resource.</p>"""
    permissions_with_grant_option: NotRequired[
        "capo_lakeformation.types.permission_list.PermissionList"
    ]
    """<p>Indicates whether to grant the ability to grant permissions (as a subset of permissions granted).</p>"""
    additional_details: NotRequired["capo_lakeformation.types.details_map.DetailsMap"]
    """<p>This attribute can be used to return any additional details of <code>PrincipalResourcePermissions</code>. Currently returns only as a RAM resource share ARN.</p>"""
    last_updated: NotRequired[
        "capo_lakeformation.types.last_modified_timestamp.LastModifiedTimestamp"
    ]
    """<p>The date and time when the resource was last updated.</p>"""
    last_updated_by: NotRequired["capo_lakeformation.types.name_string.NameString"]
    """<p>The user who updated the record.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PrincipalResourcePermissions:
    out: PrincipalResourcePermissions = {}  # type: ignore[typeddict-item]
    if data.get("Principal") is not None:
        import capo_lakeformation.types.data_lake_principal

        out["principal"] = (
            capo_lakeformation.types.data_lake_principal._deserialize_json(
                data["Principal"]
            )
        )
    if data.get("Resource") is not None:
        import capo_lakeformation.types.resource

        out["resource"] = capo_lakeformation.types.resource._deserialize_json(
            data["Resource"]
        )
    if data.get("Condition") is not None:
        import capo_lakeformation.types.condition

        out["condition"] = capo_lakeformation.types.condition._deserialize_json(
            data["Condition"]
        )
    if data.get("Permissions") is not None:
        import capo_lakeformation.types.permission_list

        out["permissions"] = capo_lakeformation.types.permission_list._deserialize_json(
            data["Permissions"]
        )
    if data.get("PermissionsWithGrantOption") is not None:
        import capo_lakeformation.types.permission_list

        out["permissions_with_grant_option"] = (
            capo_lakeformation.types.permission_list._deserialize_json(
                data["PermissionsWithGrantOption"]
            )
        )
    if data.get("AdditionalDetails") is not None:
        import capo_lakeformation.types.details_map

        out["additional_details"] = (
            capo_lakeformation.types.details_map._deserialize_json(
                data["AdditionalDetails"]
            )
        )
    if data.get("LastUpdated") is not None:
        import capo_lakeformation.types.last_modified_timestamp

        out["last_updated"] = (
            capo_lakeformation.types.last_modified_timestamp._deserialize_json(
                data["LastUpdated"]
            )
        )
    if data.get("LastUpdatedBy") is not None:
        out["last_updated_by"] = data["LastUpdatedBy"]
    return out
