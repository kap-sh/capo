"""Generated from Smithy shape ``com.amazonaws.deadline#JobMembers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.job_member

JobMembers: TypeAlias = list["capo_deadline.types.job_member.JobMember"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobMembers:
    import capo_deadline.types.job_member

    out: JobMembers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.job_member._deserialize_json(item))
    return out
