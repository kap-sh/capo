"""Generated from Smithy shape ``com.amazonaws.qbusiness#Principal``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qbusiness.errors import SerializationError
from capo_qbusiness.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qbusiness.types.principal_group
    import capo_qbusiness.types.principal_user


class PrincipalUserMember(TypedDict, closed=True):
    user: "capo_qbusiness.types.principal_user.PrincipalUser"


class PrincipalGroupMember(TypedDict, closed=True):
    group: "capo_qbusiness.types.principal_group.PrincipalGroup"


Principal: TypeAlias = PrincipalUserMember | PrincipalGroupMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Principal) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Principal: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "user" in value:
        import capo_qbusiness.types.principal_user

        return {
            "user": capo_qbusiness.types.principal_user._serialize_json(value["user"])
        }
    elif "group" in value:
        import capo_qbusiness.types.principal_group

        return {
            "group": capo_qbusiness.types.principal_group._serialize_json(
                value["group"]
            )
        }
    else:
        raise SerializationError("Principal: no variant present")
