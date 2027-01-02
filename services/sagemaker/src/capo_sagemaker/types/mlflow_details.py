"""Generated from Smithy shape ``com.amazonaws.sagemaker#MlflowDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.mlflow_experiment_id
    import capo_sagemaker.types.mlflow_run_id


class MlflowDetails(TypedDict, closed=True):
    mlflow_experiment_id: NotRequired[
        "capo_sagemaker.types.mlflow_experiment_id.MlflowExperimentId"
    ]
    """<p> The MLflow experiment ID used for this job. </p>"""
    mlflow_run_id: NotRequired["capo_sagemaker.types.mlflow_run_id.MlflowRunId"]
    """<p> The MLflow run ID used for this job. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MlflowDetails:
    out: MlflowDetails = {}  # type: ignore[typeddict-item]
    if data.get("MlflowExperimentId") is not None:
        out["mlflow_experiment_id"] = data["MlflowExperimentId"]
    if data.get("MlflowRunId") is not None:
        out["mlflow_run_id"] = data["MlflowRunId"]
    return out
