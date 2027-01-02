"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeBatchInferenceJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.batch_inference_job


class DescribeBatchInferenceJobResponse(TypedDict, closed=True):
    batch_inference_job: NotRequired[
        "capo_personalize.types.batch_inference_job.BatchInferenceJob"
    ]
    """<p>Information on the specified batch inference job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeBatchInferenceJobResponse:
    out: DescribeBatchInferenceJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("batchInferenceJob") is not None:
        import capo_personalize.types.batch_inference_job

        out["batch_inference_job"] = (
            capo_personalize.types.batch_inference_job._deserialize_aws_json_1_1(
                data["batchInferenceJob"]
            )
        )
    return out
