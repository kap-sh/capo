"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIBenchmarkJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_benchmark_job_arn
    import capo_sagemaker.types.ai_benchmark_job_status
    import capo_sagemaker.types.ai_entity_name
    import capo_sagemaker.types.timestamp


class AIBenchmarkJobSummary(TypedDict, closed=True):
    ai_benchmark_job_name: NotRequired[
        "capo_sagemaker.types.ai_entity_name.AIEntityName"
    ]
    """<p>The name of the benchmark job.</p>"""
    ai_benchmark_job_arn: NotRequired[
        "capo_sagemaker.types.ai_benchmark_job_arn.AIBenchmarkJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the benchmark job.</p>"""
    ai_benchmark_job_status: NotRequired[
        "capo_sagemaker.types.ai_benchmark_job_status.AIBenchmarkJobStatus"
    ]
    """<p>The status of the benchmark job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when the benchmark job was created.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when the benchmark job completed.</p>"""
    ai_workload_config_name: NotRequired[
        "capo_sagemaker.types.ai_entity_name.AIEntityName"
    ]
    """<p>The name of the AI workload configuration used by the benchmark job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AIBenchmarkJobSummary:
    out: AIBenchmarkJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("AIBenchmarkJobName") is not None:
        out["ai_benchmark_job_name"] = data["AIBenchmarkJobName"]
    if data.get("AIBenchmarkJobArn") is not None:
        out["ai_benchmark_job_arn"] = data["AIBenchmarkJobArn"]
    if data.get("AIBenchmarkJobStatus") is not None:
        import capo_sagemaker.types.ai_benchmark_job_status

        out["ai_benchmark_job_status"] = (
            capo_sagemaker.types.ai_benchmark_job_status._deserialize_aws_json_1_1(
                data["AIBenchmarkJobStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("AIWorkloadConfigName") is not None:
        out["ai_workload_config_name"] = data["AIWorkloadConfigName"]
    return out
