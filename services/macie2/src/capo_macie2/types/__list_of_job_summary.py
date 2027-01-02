"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfJobSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.job_summary

__listOfJobSummary: TypeAlias = list["capo_macie2.types.job_summary.JobSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfJobSummary:
    import capo_macie2.types.job_summary

    out: __listOfJobSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.job_summary._deserialize_json(item))
    return out
