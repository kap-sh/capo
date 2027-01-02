"""Generated from Smithy shape ``com.amazonaws.deadline#JobSearchSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.job_search_summary

JobSearchSummaries: TypeAlias = list[
    "capo_deadline.types.job_search_summary.JobSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobSearchSummaries:
    import capo_deadline.types.job_search_summary

    out: JobSearchSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.job_search_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: JobSearchSummaries) -> list[Any]:
    import capo_deadline.types.job_search_summary

    return [
        capo_deadline.types.job_search_summary._redact_sensitive(item) for item in value
    ]
