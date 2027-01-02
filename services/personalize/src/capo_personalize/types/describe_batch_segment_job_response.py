"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeBatchSegmentJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.batch_segment_job


class DescribeBatchSegmentJobResponse(TypedDict, closed=True):
    batch_segment_job: NotRequired[
        "capo_personalize.types.batch_segment_job.BatchSegmentJob"
    ]
    """<p>Information on the specified batch segment job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeBatchSegmentJobResponse:
    out: DescribeBatchSegmentJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("batchSegmentJob") is not None:
        import capo_personalize.types.batch_segment_job

        out["batch_segment_job"] = (
            capo_personalize.types.batch_segment_job._deserialize_aws_json_1_1(
                data["batchSegmentJob"]
            )
        )
    return out
