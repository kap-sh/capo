"""Generated from Smithy shape ``com.amazonaws.backupsearch#SearchJobBackupsResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.search_job_backups_result

SearchJobBackupsResults: TypeAlias = list[
    "capo_backupsearch.types.search_job_backups_result.SearchJobBackupsResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SearchJobBackupsResults:
    import capo_backupsearch.types.search_job_backups_result

    out: SearchJobBackupsResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backupsearch.types.search_job_backups_result._deserialize_json(item)
        )
    return out
