"""Generated from Smithy shape ``com.amazonaws.batch#FrontOfQuotaShareJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.long
    import capo_batch.types.string


class FrontOfQuotaShareJobSummary(TypedDict, closed=True):
    job_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The ARN for a job in a named quota share.</p>"""
    earliest_time_at_position: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the job transitioned to its current position in the quota share.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FrontOfQuotaShareJobSummary:
    out: FrontOfQuotaShareJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    if data.get("earliestTimeAtPosition") is not None:
        out["earliest_time_at_position"] = data["earliestTimeAtPosition"]
    return out
