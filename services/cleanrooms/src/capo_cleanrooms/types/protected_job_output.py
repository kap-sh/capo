"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_member_output_list
    import capo_cleanrooms.types.protected_job_s3_output


class ProtectedJobOutputS3Member(TypedDict, closed=True):
    s3: "capo_cleanrooms.types.protected_job_s3_output.ProtectedJobS3Output"


class ProtectedJobOutputMemberListMember(TypedDict, closed=True):
    memberList: "capo_cleanrooms.types.protected_job_member_output_list.ProtectedJobMemberOutputList"


ProtectedJobOutput: TypeAlias = (
    ProtectedJobOutputS3Member | ProtectedJobOutputMemberListMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProtectedJobOutput:
    if data.get("s3") is not None:
        import capo_cleanrooms.types.protected_job_s3_output

        return {
            "s3": capo_cleanrooms.types.protected_job_s3_output._deserialize_json(
                data["s3"]
            )
        }
    elif data.get("memberList") is not None:
        import capo_cleanrooms.types.protected_job_member_output_list

        return {
            "memberList": capo_cleanrooms.types.protected_job_member_output_list._deserialize_json(
                data["memberList"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ProtectedJobOutput: no recognized variant key")
