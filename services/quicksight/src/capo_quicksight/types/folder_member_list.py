"""Generated from Smithy shape ``com.amazonaws.quicksight#FolderMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.member_id_arn_pair

FolderMemberList: TypeAlias = list[
    "capo_quicksight.types.member_id_arn_pair.MemberIdArnPair"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FolderMemberList:
    import capo_quicksight.types.member_id_arn_pair

    out: FolderMemberList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.member_id_arn_pair._deserialize_json(item))
    return out
