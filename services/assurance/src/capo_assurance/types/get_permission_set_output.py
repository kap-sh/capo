"""Generated from Smithy shape ``com.amazonaws.assurance#GetPermissionSetOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError

if TYPE_CHECKING:
    import capo_assurance.types.permission_set_detail


class GetPermissionSetOutput(TypedDict, closed=True):
    permission_set: "capo_assurance.types.permission_set_detail.PermissionSetDetail"
    """<p>The permission set.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetPermissionSetOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.permission_set_detail

    out["permissionSet"] = capo_assurance.types.permission_set_detail.serialize_cbor(
        value["permission_set"]
    )
    return out


def deserialize_cbor(data: dict) -> GetPermissionSetOutput:
    out: GetPermissionSetOutput = {}  # type: ignore[typeddict-item]
    if data.get("permissionSet") is not None:
        import capo_assurance.types.permission_set_detail

        out["permission_set"] = (
            capo_assurance.types.permission_set_detail.deserialize_cbor(
                data["permissionSet"]
            )
        )
    else:
        raise DeserializationError("GetPermissionSetOutput.permission_set required")
    return out
