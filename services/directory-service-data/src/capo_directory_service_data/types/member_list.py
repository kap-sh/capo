"""Generated from Smithy shape ``com.amazonaws.directoryservicedata#MemberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service_data.types.member

MemberList: TypeAlias = list["capo_directory_service_data.types.member.Member"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberList:
    import capo_directory_service_data.types.member

    out: MemberList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_directory_service_data.types.member._deserialize_json(item))
    return out
