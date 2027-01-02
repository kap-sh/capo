"""Generated from Smithy shape ``com.amazonaws.personalize#BatchInferenceJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.batch_inference_job_summary

BatchInferenceJobs: TypeAlias = list[
    "capo_personalize.types.batch_inference_job_summary.BatchInferenceJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchInferenceJobs:
    import capo_personalize.types.batch_inference_job_summary

    out: BatchInferenceJobs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.batch_inference_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
