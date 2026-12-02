"""Generated from Smithy shape ``com.amazonaws.assurance#PermissionSetAssignment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.assignment_id
    import capo_assurance.types.permission_set_id
    import capo_assurance.types.principal_id
    import capo_assurance.types.principal_type
    import capo_assurance.types.scope_id
    import capo_assurance.types.scope_type


class PermissionSetAssignment(TypedDict, closed=True):
    assignment_id: "capo_assurance.types.assignment_id.AssignmentId"
    """<p>The unique identifier of the permission set assignment.</p>"""
    principal_type: "capo_assurance.types.principal_type.PrincipalType"
    """<p>The type of principal the permission set is assigned to.</p>"""
    principal_id: "capo_assurance.types.principal_id.PrincipalId"
    """<p>The unique identifier of the principal the permission set is assigned to.</p>"""
    permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId"
    """<p>The identifier of the permission set.</p>"""
    scope_type: NotRequired["capo_assurance.types.scope_type.ScopeType"]
    """<p>The type of the assignment scope. ENVIRONMENT for an environment-wide assignment, PROJECT when the assignment is scoped to the project named by scopeId.</p>"""
    scope_id: NotRequired["capo_assurance.types.scope_id.ScopeId"]
    """<p>The identifier of the scoped resource. Omitted for environment-wide assignments.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the assignment was created.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PermissionSetAssignment) -> dict:
    out: dict = {}
    out["assignmentId"] = value["assignment_id"]
    import capo_assurance.types.principal_type

    out["principalType"] = capo_assurance.types.principal_type.serialize_cbor(
        value["principal_type"]
    )
    out["principalId"] = value["principal_id"]
    out["permissionSetId"] = value["permission_set_id"]
    if "scope_type" in value:
        import capo_assurance.types.scope_type

        out["scopeType"] = capo_assurance.types.scope_type.serialize_cbor(
            value["scope_type"]
        )
    if "scope_id" in value:
        out["scopeId"] = value["scope_id"]
    import capo_assurance.types._prelude.timestamp

    out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    return out


def deserialize_cbor(data: dict) -> PermissionSetAssignment:
    out: PermissionSetAssignment = {}  # type: ignore[typeddict-item]
    if data.get("assignmentId") is not None:
        out["assignment_id"] = data["assignmentId"]
    else:
        out["assignment_id"] = ""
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
    if data.get("scopeType") is not None:
        import capo_assurance.types.scope_type

        out["scope_type"] = capo_assurance.types.scope_type.deserialize_cbor(
            data["scopeType"]
        )
    if data.get("scopeId") is not None:
        out["scope_id"] = data["scopeId"]
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
