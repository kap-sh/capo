"""Generated from Smithy shape ``com.amazonaws.sagemaker#StopAIBenchmarkJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_benchmark_job_arn


class StopAIBenchmarkJobResponse(TypedDict, closed=True):
    ai_benchmark_job_arn: NotRequired[
        "capo_sagemaker.types.ai_benchmark_job_arn.AIBenchmarkJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the stopped benchmark job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StopAIBenchmarkJobResponse:
    out: StopAIBenchmarkJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("AIBenchmarkJobArn") is not None:
        out["ai_benchmark_job_arn"] = data["AIBenchmarkJobArn"]
    return out
