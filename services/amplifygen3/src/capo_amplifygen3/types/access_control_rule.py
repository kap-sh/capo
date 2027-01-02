"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessControlRule``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError, SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_rule_condition_list


class AccessControlRuleAnyAuthenticatedUserMember(TypedDict, closed=True):
    AnyAuthenticatedUser: "None"


class AccessControlRuleUserClaimsMember(TypedDict, closed=True):
    UserClaims: (
        "capo_amplifygen3.types.access_rule_condition_list.AccessRuleConditionList"
    )


AccessControlRule: TypeAlias = (
    AccessControlRuleAnyAuthenticatedUserMember
    | AccessControlRuleUserClaimsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AccessControlRule) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AccessControlRule: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "AnyAuthenticatedUser" in value:
        return {"AnyAuthenticatedUser": {}}
    elif "UserClaims" in value:
        import capo_amplifygen3.types.access_rule_condition_list

        return {
            "UserClaims": capo_amplifygen3.types.access_rule_condition_list._serialize_json(
                value["UserClaims"]
            )
        }
    else:
        raise SerializationError("AccessControlRule: no variant present")


def _deserialize_json(data: dict) -> AccessControlRule:
    if data.get("AnyAuthenticatedUser") is not None:
        return {"AnyAuthenticatedUser": None}
    elif data.get("UserClaims") is not None:
        import capo_amplifygen3.types.access_rule_condition_list

        return {
            "UserClaims": capo_amplifygen3.types.access_rule_condition_list._deserialize_json(
                data["UserClaims"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AccessControlRule: no recognized variant key")
