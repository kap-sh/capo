"""Generated from Smithy shape ``com.amazonaws.mgn#DescribeJobsRequestFiltersJobIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.job_id

DescribeJobsRequestFiltersJobIDs: TypeAlias = list["capo_mgn.types.job_id.JobID"]


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeJobsRequestFiltersJobIDs) -> list:
    return list(value)
