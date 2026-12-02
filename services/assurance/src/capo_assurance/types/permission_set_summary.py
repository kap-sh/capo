"""Generated from Smithy shape ``com.amazonaws.assurance#PermissionSetSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.permission_set_id
    import capo_assurance.types.permission_set_name


class PermissionSetSummary(TypedDict, closed=True):
    permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId"
    """<p>The identifier of the permission set.</p>"""
    name: "capo_assurance.types.permission_set_name.PermissionSetName"
    """<p>The name of the permission set.</p>"""
    permission_count: "int"
    """<p>The number of permissions in the permission set.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PermissionSetSummary) -> dict:
    out: dict = {}
    out["permissionSetId"] = value["permission_set_id"]
    out["name"] = value["name"]
    out["permissionCount"] = value["permission_count"]
    return out


def deserialize_cbor(data: dict) -> PermissionSetSummary:
    out: PermissionSetSummary = {}  # type: ignore[typeddict-item]
    if data.get("permissionSetId") is not None:
        out["permission_set_id"] = data["permissionSetId"]
    else:
        out["permission_set_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("permissionCount") is not None:
        out["permission_count"] = data["permissionCount"]
    else:
        out["permission_count"] = 0
    return out
