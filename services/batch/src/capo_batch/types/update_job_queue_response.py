"""Generated from Smithy shape ``com.amazonaws.batch#UpdateJobQueueResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class UpdateJobQueueResponse(TypedDict, closed=True):
    job_queue_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the job queue.</p>"""
    job_queue_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the job queue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateJobQueueResponse:
    out: UpdateJobQueueResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobQueueName") is not None:
        out["job_queue_name"] = data["jobQueueName"]
    if data.get("jobQueueArn") is not None:
        out["job_queue_arn"] = data["jobQueueArn"]
    return out
