"""Generated from Smithy shape ``com.amazonaws.batch#TerminateServiceJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class TerminateServiceJobRequest(TypedDict, closed=True):
    job_id: NotRequired["capo_batch.types.string.String"]
    """<p>The service job ID of the service job to terminate.</p>"""
    reason: NotRequired["capo_batch.types.string.String"]
    """<p>A message to attach to the service job that explains the reason for terminating it. This message is returned by <code>DescribeServiceJob</code> operations on the service job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TerminateServiceJobRequest) -> dict:
    out: dict = {}
    if "job_id" in value:
        out["jobId"] = value["job_id"]
    if "reason" in value:
        out["reason"] = value["reason"]
    return out
