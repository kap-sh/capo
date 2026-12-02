"""Generated from Smithy shape ``com.amazonaws.assurance#CreatePermissionSetOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.permission_set_id


class CreatePermissionSetOutput(TypedDict, closed=True):
    permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId"
    """<p>The identifier of the newly created permission set.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreatePermissionSetOutput) -> dict:
    out: dict = {}
    out["permissionSetId"] = value["permission_set_id"]
    return out


def deserialize_cbor(data: dict) -> CreatePermissionSetOutput:
    out: CreatePermissionSetOutput = {}  # type: ignore[typeddict-item]
    if data.get("permissionSetId") is not None:
        out["permission_set_id"] = data["permissionSetId"]
    else:
        out["permission_set_id"] = ""
    return out
