"""Generated from Smithy shape ``com.amazonaws.assurance#UpdatePermissionSetInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.permission_set_description
    import capo_assurance.types.permission_set_id
    import capo_assurance.types.permission_set_name
    import capo_assurance.types.permissions_list


class UpdatePermissionSetInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId"
    """<p>The identifier of the permission set.</p>"""
    name: NotRequired["capo_assurance.types.permission_set_name.PermissionSetName"]
    """<p>The name of the permission set.</p>"""
    description: NotRequired[
        "capo_assurance.types.permission_set_description.PermissionSetDescription"
    ]
    """<p>A description of the permission set.</p>"""
    permissions: NotRequired["capo_assurance.types.permissions_list.PermissionsList"]
    """<p>The permissions granted by the permission set.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdatePermissionSetInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["permissionSetId"] = value["permission_set_id"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "permissions" in value:
        import capo_assurance.types.permissions_list

        out["permissions"] = capo_assurance.types.permissions_list._serialize_cbor(
            value["permissions"]
        )
    return out
