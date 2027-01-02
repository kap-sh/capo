"""Generated from Smithy shape ``com.amazonaws.location#JobsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.job_status


class JobsFilter(TypedDict, closed=True):
    job_status: NotRequired["capo_location.types.job_status.JobStatus"]
    """<p>Filter by job status.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JobsFilter) -> dict:
    out: dict = {}
    if "job_status" in value:
        out["JobStatus"] = value["job_status"]
    return out
