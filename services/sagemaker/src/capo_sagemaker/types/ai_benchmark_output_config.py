"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIBenchmarkOutputConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_mlflow_config
    import capo_sagemaker.types.s3_uri


class AIBenchmarkOutputConfig(TypedDict, closed=True):
    s3_output_location: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 URI where benchmark results are stored.</p>"""
    mlflow_config: NotRequired["capo_sagemaker.types.ai_mlflow_config.AIMlflowConfig"]
    """<p>The MLflow tracking configuration for the job. If you don't specify this parameter, MLflow tracking is disabled.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIBenchmarkOutputConfig) -> dict:
    out: dict = {}
    if "s3_output_location" in value:
        out["S3OutputLocation"] = value["s3_output_location"]
    if "mlflow_config" in value:
        import capo_sagemaker.types.ai_mlflow_config

        out["MlflowConfig"] = (
            capo_sagemaker.types.ai_mlflow_config._serialize_aws_json_1_1(
                value["mlflow_config"]
            )
        )
    return out
