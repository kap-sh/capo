"""Generated from Smithy shape ``com.amazonaws.assurance#AssignPermissionSetInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assignment_scope_list
    import capo_assurance.types.environment_arn
    import capo_assurance.types.permission_set_id
    import capo_assurance.types.principal_id
    import capo_assurance.types.principal_type


class AssignPermissionSetInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    principal_type: "capo_assurance.types.principal_type.PrincipalType"
    """<p>The type of principal the permission set is assigned to.</p>"""
    principal_id: "capo_assurance.types.principal_id.PrincipalId"
    """<p>The unique identifier of the principal the permission set is assigned to.</p>"""
    permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId"
    """<p>The identifier of the permission set.</p>"""
    scopes: NotRequired[
        "capo_assurance.types.assignment_scope_list.AssignmentScopeList"
    ]
    """<p>The scopes the assignment applies to.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssignPermissionSetInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    import capo_assurance.types.principal_type

    out["principalType"] = capo_assurance.types.principal_type.serialize_cbor(
        value["principal_type"]
    )
    out["principalId"] = value["principal_id"]
    out["permissionSetId"] = value["permission_set_id"]
    if "scopes" in value:
        import capo_assurance.types.assignment_scope_list

        out["scopes"] = capo_assurance.types.assignment_scope_list.serialize_cbor(
            value["scopes"]
        )
    return out


def deserialize_cbor(data: dict) -> AssignPermissionSetInput:
    out: AssignPermissionSetInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("principalType") is not None:
        import capo_assurance.types.principal_type

        out["principal_type"] = capo_assurance.types.principal_type.deserialize_cbor(
            data["principalType"]
        )
    else:
        import typing

        out["principal_type"] = typing.cast(
            "capo_assurance.types.principal_type.PrincipalType", ""
        )
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    else:
        out["principal_id"] = ""
    if data.get("permissionSetId") is not None:
        out["permission_set_id"] = data["permissionSetId"]
    else:
        out["permission_set_id"] = ""
    if data.get("scopes") is not None:
        import capo_assurance.types.assignment_scope_list

        out["scopes"] = capo_assurance.types.assignment_scope_list.deserialize_cbor(
            data["scopes"]
        )
    return out
