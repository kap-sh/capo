"""Generated from Smithy shape ``com.amazonaws.personalize#CreateBatchSegmentJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class CreateBatchSegmentJobResponse(TypedDict, closed=True):
    batch_segment_job_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The ARN of the batch segment job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateBatchSegmentJobResponse:
    out: CreateBatchSegmentJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("batchSegmentJobArn") is not None:
        out["batch_segment_job_arn"] = data["batchSegmentJobArn"]
    return out
