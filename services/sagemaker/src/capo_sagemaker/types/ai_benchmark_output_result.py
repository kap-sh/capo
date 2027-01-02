"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIBenchmarkOutputResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_cloud_watch_logs_list
    import capo_sagemaker.types.ai_mlflow_config
    import capo_sagemaker.types.s3_uri


class AIBenchmarkOutputResult(TypedDict, closed=True):
    s3_output_location: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 URI where benchmark results are stored.</p>"""
    cloud_watch_logs: NotRequired[
        "capo_sagemaker.types.ai_cloud_watch_logs_list.AICloudWatchLogsList"
    ]
    """<p>The CloudWatch log information for the benchmark job.</p>"""
    mlflow_config: NotRequired["capo_sagemaker.types.ai_mlflow_config.AIMlflowConfig"]
    """<p>The MLflow tracking configuration for the job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AIBenchmarkOutputResult:
    out: AIBenchmarkOutputResult = {}  # type: ignore[typeddict-item]
    if data.get("S3OutputLocation") is not None:
        out["s3_output_location"] = data["S3OutputLocation"]
    if data.get("CloudWatchLogs") is not None:
        import capo_sagemaker.types.ai_cloud_watch_logs_list

        out["cloud_watch_logs"] = (
            capo_sagemaker.types.ai_cloud_watch_logs_list._deserialize_aws_json_1_1(
                data["CloudWatchLogs"]
            )
        )
    if data.get("MlflowConfig") is not None:
        import capo_sagemaker.types.ai_mlflow_config

        out["mlflow_config"] = (
            capo_sagemaker.types.ai_mlflow_config._deserialize_aws_json_1_1(
                data["MlflowConfig"]
            )
        )
    return out
