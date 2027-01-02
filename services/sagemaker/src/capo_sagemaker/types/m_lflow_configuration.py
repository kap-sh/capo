"""Generated from Smithy shape ``com.amazonaws.sagemaker#MLflowConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.m_lflow_arn
    import capo_sagemaker.types.mlflow_experiment_entity_name


class MLflowConfiguration(TypedDict, closed=True):
    mlflow_resource_arn: NotRequired["capo_sagemaker.types.m_lflow_arn.MLflowArn"]
    """<p> The Amazon Resource Name (ARN) of MLflow configuration resource. </p>"""
    mlflow_experiment_name: NotRequired[
        "capo_sagemaker.types.mlflow_experiment_entity_name.MlflowExperimentEntityName"
    ]
    """<p> The name of the MLflow configuration. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MLflowConfiguration:
    out: MLflowConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("MlflowResourceArn") is not None:
        out["mlflow_resource_arn"] = data["MlflowResourceArn"]
    if data.get("MlflowExperimentName") is not None:
        out["mlflow_experiment_name"] = data["MlflowExperimentName"]
    return out
