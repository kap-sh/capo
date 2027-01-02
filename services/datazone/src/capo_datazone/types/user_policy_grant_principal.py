"""Generated from Smithy shape ``com.amazonaws.datazone#UserPolicyGrantPrincipal``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError, SerializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.all_users_grant_filter
    import capo_datazone.types.user_identifier


class UserPolicyGrantPrincipalUserIdentifierMember(TypedDict, closed=True):
    userIdentifier: "capo_datazone.types.user_identifier.UserIdentifier"


class UserPolicyGrantPrincipalAllUsersGrantFilterMember(TypedDict, closed=True):
    allUsersGrantFilter: (
        "capo_datazone.types.all_users_grant_filter.AllUsersGrantFilter"
    )


UserPolicyGrantPrincipal: TypeAlias = (
    UserPolicyGrantPrincipalUserIdentifierMember
    | UserPolicyGrantPrincipalAllUsersGrantFilterMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: UserPolicyGrantPrincipal) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UserPolicyGrantPrincipal: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "userIdentifier" in value:
        return {"userIdentifier": value["userIdentifier"]}
    elif "allUsersGrantFilter" in value:
        import capo_datazone.types.all_users_grant_filter

        return {
            "allUsersGrantFilter": capo_datazone.types.all_users_grant_filter._serialize_json(
                value["allUsersGrantFilter"]
            )
        }
    else:
        raise SerializationError("UserPolicyGrantPrincipal: no variant present")


def _deserialize_json(data: dict) -> UserPolicyGrantPrincipal:
    if data.get("userIdentifier") is not None:
        return {"userIdentifier": data["userIdentifier"]}
    elif data.get("allUsersGrantFilter") is not None:
        import capo_datazone.types.all_users_grant_filter

        return {
            "allUsersGrantFilter": capo_datazone.types.all_users_grant_filter._deserialize_json(
                data["allUsersGrantFilter"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "UserPolicyGrantPrincipal: no recognized variant key"
        )
