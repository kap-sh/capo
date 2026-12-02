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
def serialize_cbor(value: UpdatePermissionSetInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["permissionSetId"] = value["permission_set_id"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "permissions" in value:
        import capo_assurance.types.permissions_list

        out["permissions"] = capo_assurance.types.permissions_list.serialize_cbor(
            value["permissions"]
        )
    return out


def deserialize_cbor(data: dict) -> UpdatePermissionSetInput:
    out: UpdatePermissionSetInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("permissionSetId") is not None:
        out["permission_set_id"] = data["permissionSetId"]
    else:
        out["permission_set_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("permissions") is not None:
        import capo_assurance.types.permissions_list

        out["permissions"] = capo_assurance.types.permissions_list.deserialize_cbor(
            data["permissions"]
        )
    return out
