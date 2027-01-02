"""Generated from Smithy shape ``com.amazonaws.batch#DescribeServiceJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class DescribeServiceJobRequest(TypedDict, closed=True):
    job_id: NotRequired["capo_batch.types.string.String"]
    """<p>The job ID for the service job to describe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeServiceJobRequest) -> dict:
    out: dict = {}
    if "job_id" in value:
        out["jobId"] = value["job_id"]
    return out
