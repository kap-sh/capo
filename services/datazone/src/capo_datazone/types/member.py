"""Generated from Smithy shape ``com.amazonaws.datazone#Member``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import SerializationError
from capo_datazone.types._unknown import UnknownUnionMember


class MemberUserIdentifierMember(TypedDict, closed=True):
    userIdentifier: "str"


class MemberGroupIdentifierMember(TypedDict, closed=True):
    groupIdentifier: "str"


Member: TypeAlias = (
    MemberUserIdentifierMember | MemberGroupIdentifierMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: Member) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Member: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "userIdentifier" in value:
        return {"userIdentifier": value["userIdentifier"]}
    elif "groupIdentifier" in value:
        return {"groupIdentifier": value["groupIdentifier"]}
    else:
        raise SerializationError("Member: no variant present")
