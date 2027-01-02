"""Generated from Smithy shape ``com.amazonaws.wisdom#ImportJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wisdom.types.import_job_summary

ImportJobList: TypeAlias = list["capo_wisdom.types.import_job_summary.ImportJobSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportJobList:
    import capo_wisdom.types.import_job_summary

    out: ImportJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wisdom.types.import_job_summary._deserialize_json(item))
    return out
