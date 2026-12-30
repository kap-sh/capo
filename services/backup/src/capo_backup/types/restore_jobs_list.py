"""Generated from Smithy shape ``com.amazonaws.backup#RestoreJobsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.restore_jobs_list_member

RestoreJobsList: TypeAlias = list[
    "capo_backup.types.restore_jobs_list_member.RestoreJobsListMember"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RestoreJobsList:
    import capo_backup.types.restore_jobs_list_member

    out: RestoreJobsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.restore_jobs_list_member.deserialize_json(item))
    return out
