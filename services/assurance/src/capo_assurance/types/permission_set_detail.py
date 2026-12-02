"""Generated from Smithy shape ``com.amazonaws.assurance#PermissionSetDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.permission_set_description
    import capo_assurance.types.permission_set_id
    import capo_assurance.types.permission_set_name
    import capo_assurance.types.permissions_list


class PermissionSetDetail(TypedDict, closed=True):
    permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId"
    """<p>The identifier of the permission set.</p>"""
    name: "capo_assurance.types.permission_set_name.PermissionSetName"
    """<p>The name of the permission set.</p>"""
    description: NotRequired[
        "capo_assurance.types.permission_set_description.PermissionSetDescription"
    ]
    """<p>A description of the permission set.</p>"""
    permissions: "capo_assurance.types.permissions_list.PermissionsList"
    """<p>The permissions granted by the permission set.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the permission set was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the permission set was last updated.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PermissionSetDetail) -> dict:
    out: dict = {}
    out["permissionSetId"] = value["permission_set_id"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_assurance.types.permissions_list

    out["permissions"] = capo_assurance.types.permissions_list.serialize_cbor(
        value["permissions"]
    )
    import capo_assurance.types._prelude.timestamp

    out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["updated_at"]
        )
    return out


def deserialize_cbor(data: dict) -> PermissionSetDetail:
    out: PermissionSetDetail = {}  # type: ignore[typeddict-item]
    if data.get("permissionSetId") is not None:
        out["permission_set_id"] = data["permissionSetId"]
    else:
        out["permission_set_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("permissions") is not None:
        import capo_assurance.types.permissions_list

        out["permissions"] = capo_assurance.types.permissions_list.deserialize_cbor(
            data["permissions"]
        )
    else:
        out["permissions"] = []
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    return out
