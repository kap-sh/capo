"""Generated from Smithy shape ``com.amazonaws.context#AccessConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.iam_role_access


class AccessConfigIamRoleMember(TypedDict, closed=True):
    iamRole: "capo_context.types.iam_role_access.IamRoleAccess"


AccessConfig: TypeAlias = AccessConfigIamRoleMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AccessConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AccessConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "iamRole" in value:
        import capo_context.types.iam_role_access

        return {
            "iamRole": capo_context.types.iam_role_access._serialize_cbor(
                value["iamRole"]
            )
        }
    else:
        raise SerializationError("AccessConfig: no variant present")


def _deserialize_cbor(data: dict) -> AccessConfig:
    if data.get("iamRole") is not None:
        import capo_context.types.iam_role_access

        return {
            "iamRole": capo_context.types.iam_role_access._deserialize_cbor(
                data["iamRole"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AccessConfig: no recognized variant key")
