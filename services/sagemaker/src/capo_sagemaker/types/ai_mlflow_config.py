"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIMlflowConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_mlflow_experiment_name
    import capo_sagemaker.types.ai_mlflow_resource_arn
    import capo_sagemaker.types.ai_mlflow_run_name


class AIMlflowConfig(TypedDict, closed=True):
    mlflow_resource_arn: NotRequired[
        "capo_sagemaker.types.ai_mlflow_resource_arn.AIMlflowResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the SageMaker managed MLflow resource.</p>"""
    mlflow_experiment_name: NotRequired[
        "capo_sagemaker.types.ai_mlflow_experiment_name.AIMlflowExperimentName"
    ]
    """<p>The MLflow experiment name used for tracking.</p>"""
    mlflow_run_name: NotRequired[
        "capo_sagemaker.types.ai_mlflow_run_name.AIMlflowRunName"
    ]
    """<p>The MLflow run name used for tracking.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIMlflowConfig) -> dict:
    out: dict = {}
    if "mlflow_resource_arn" in value:
        out["MlflowResourceArn"] = value["mlflow_resource_arn"]
    if "mlflow_experiment_name" in value:
        out["MlflowExperimentName"] = value["mlflow_experiment_name"]
    if "mlflow_run_name" in value:
        out["MlflowRunName"] = value["mlflow_run_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIMlflowConfig:
    out: AIMlflowConfig = {}  # type: ignore[typeddict-item]
    if data.get("MlflowResourceArn") is not None:
        out["mlflow_resource_arn"] = data["MlflowResourceArn"]
    if data.get("MlflowExperimentName") is not None:
        out["mlflow_experiment_name"] = data["MlflowExperimentName"]
    if data.get("MlflowRunName") is not None:
        out["mlflow_run_name"] = data["MlflowRunName"]
    return out
