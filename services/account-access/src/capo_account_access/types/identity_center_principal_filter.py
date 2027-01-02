"""Generated from Smithy shape ``com.amazonaws.accountaccess#IdentityCenterPrincipalFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_account_access.errors import SerializationError
from capo_account_access.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_account_access.types.group_id
    import capo_account_access.types.user_id


class IdentityCenterPrincipalFilterUserIdMember(TypedDict, closed=True):
    userId: "capo_account_access.types.user_id.UserId"


class IdentityCenterPrincipalFilterGroupIdMember(TypedDict, closed=True):
    groupId: "capo_account_access.types.group_id.GroupId"


IdentityCenterPrincipalFilter: TypeAlias = (
    IdentityCenterPrincipalFilterUserIdMember
    | IdentityCenterPrincipalFilterGroupIdMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IdentityCenterPrincipalFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdentityCenterPrincipalFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "userId" in value:
        return {"userId": value["userId"]}
    elif "groupId" in value:
        return {"groupId": value["groupId"]}
    else:
        raise SerializationError("IdentityCenterPrincipalFilter: no variant present")
