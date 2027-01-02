"""Generated from Smithy shape ``com.amazonaws.location#ListJobsResponseEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.list_jobs_response_entry

ListJobsResponseEntryList: TypeAlias = list[
    "capo_location.types.list_jobs_response_entry.ListJobsResponseEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListJobsResponseEntryList:
    import capo_location.types.list_jobs_response_entry

    out: ListJobsResponseEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_location.types.list_jobs_response_entry._deserialize_json(item))
    return out


def _redact_sensitive(value: ListJobsResponseEntryList) -> list[Any]:
    import capo_location.types.list_jobs_response_entry

    return [
        capo_location.types.list_jobs_response_entry._redact_sensitive(item)
        for item in value
    ]
