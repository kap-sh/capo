"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobMemberOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_single_member_output

ProtectedJobMemberOutputList: TypeAlias = list[
    "capo_cleanrooms.types.protected_job_single_member_output.ProtectedJobSingleMemberOutput"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ProtectedJobMemberOutputList:
    import capo_cleanrooms.types.protected_job_single_member_output

    out: ProtectedJobMemberOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.protected_job_single_member_output.deserialize_json(
                item
            )
        )
    return out
