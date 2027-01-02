"""Generated from Smithy shape ``com.amazonaws.securityhub#Target``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_securityhub.errors import DeserializationError, SerializationError
from capo_securityhub.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class TargetAccountIdMember(TypedDict, closed=True):
    AccountId: "capo_securityhub.types.non_empty_string.NonEmptyString"


class TargetOrganizationalUnitIdMember(TypedDict, closed=True):
    OrganizationalUnitId: "capo_securityhub.types.non_empty_string.NonEmptyString"


class TargetRootIdMember(TypedDict, closed=True):
    RootId: "capo_securityhub.types.non_empty_string.NonEmptyString"


Target: TypeAlias = (
    TargetAccountIdMember
    | TargetOrganizationalUnitIdMember
    | TargetRootIdMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: Target) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Target: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "AccountId" in value:
        return {"AccountId": value["AccountId"]}
    elif "OrganizationalUnitId" in value:
        return {"OrganizationalUnitId": value["OrganizationalUnitId"]}
    elif "RootId" in value:
        return {"RootId": value["RootId"]}
    else:
        raise SerializationError("Target: no variant present")


def _deserialize_json(data: dict) -> Target:
    if data.get("AccountId") is not None:
        return {"AccountId": data["AccountId"]}
    elif data.get("OrganizationalUnitId") is not None:
        return {"OrganizationalUnitId": data["OrganizationalUnitId"]}
    elif data.get("RootId") is not None:
        return {"RootId": data["RootId"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Target: no recognized variant key")
