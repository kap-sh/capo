"""Generated from Smithy shape ``com.amazonaws.sagemaker#MlflowAppSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.mlflow_app_arn
    import capo_sagemaker.types.mlflow_app_name
    import capo_sagemaker.types.mlflow_app_status
    import capo_sagemaker.types.mlflow_version
    import capo_sagemaker.types.timestamp


class MlflowAppSummary(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.mlflow_app_arn.MlflowAppArn"]
    """<p>The ARN of a listed MLflow App.</p>"""
    name: NotRequired["capo_sagemaker.types.mlflow_app_name.MlflowAppName"]
    """<p>The name of the MLflow App.</p>"""
    status: NotRequired["capo_sagemaker.types.mlflow_app_status.MlflowAppStatus"]
    """<p>The status of the MLflow App.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The creation time of a listed MLflow App.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The last modified time of a listed MLflow App.</p>"""
    mlflow_version: NotRequired["capo_sagemaker.types.mlflow_version.MlflowVersion"]
    """<p>The version of a listed MLflow App.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MlflowAppSummary:
    out: MlflowAppSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.mlflow_app_status

        out["status"] = (
            capo_sagemaker.types.mlflow_app_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("MlflowVersion") is not None:
        out["mlflow_version"] = data["MlflowVersion"]
    return out
