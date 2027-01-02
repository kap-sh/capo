"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedQueryOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_query_distribute_output
    import capo_cleanrooms.types.protected_query_member_output_list
    import capo_cleanrooms.types.protected_query_s3_output


class ProtectedQueryOutputS3Member(TypedDict, closed=True):
    s3: "capo_cleanrooms.types.protected_query_s3_output.ProtectedQueryS3Output"


class ProtectedQueryOutputMemberListMember(TypedDict, closed=True):
    memberList: "capo_cleanrooms.types.protected_query_member_output_list.ProtectedQueryMemberOutputList"


class ProtectedQueryOutputDistributeMember(TypedDict, closed=True):
    distribute: "capo_cleanrooms.types.protected_query_distribute_output.ProtectedQueryDistributeOutput"


ProtectedQueryOutput: TypeAlias = (
    ProtectedQueryOutputS3Member
    | ProtectedQueryOutputMemberListMember
    | ProtectedQueryOutputDistributeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProtectedQueryOutput:
    if data.get("s3") is not None:
        import capo_cleanrooms.types.protected_query_s3_output

        return {
            "s3": capo_cleanrooms.types.protected_query_s3_output._deserialize_json(
                data["s3"]
            )
        }
    elif data.get("memberList") is not None:
        import capo_cleanrooms.types.protected_query_member_output_list

        return {
            "memberList": capo_cleanrooms.types.protected_query_member_output_list._deserialize_json(
                data["memberList"]
            )
        }
    elif data.get("distribute") is not None:
        import capo_cleanrooms.types.protected_query_distribute_output

        return {
            "distribute": capo_cleanrooms.types.protected_query_distribute_output._deserialize_json(
                data["distribute"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ProtectedQueryOutput: no recognized variant key")
