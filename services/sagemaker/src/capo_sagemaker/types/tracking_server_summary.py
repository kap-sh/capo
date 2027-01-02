"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrackingServerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.is_tracking_server_active
    import capo_sagemaker.types.mlflow_version
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.tracking_server_arn
    import capo_sagemaker.types.tracking_server_name
    import capo_sagemaker.types.tracking_server_status


class TrackingServerSummary(TypedDict, closed=True):
    tracking_server_arn: NotRequired[
        "capo_sagemaker.types.tracking_server_arn.TrackingServerArn"
    ]
    """<p>The ARN of a listed tracking server.</p>"""
    tracking_server_name: NotRequired[
        "capo_sagemaker.types.tracking_server_name.TrackingServerName"
    ]
    """<p>The name of a listed tracking server.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The creation time of a listed tracking server.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The last modified time of a listed tracking server.</p>"""
    tracking_server_status: NotRequired[
        "capo_sagemaker.types.tracking_server_status.TrackingServerStatus"
    ]
    """<p>The creation status of a listed tracking server.</p>"""
    is_active: NotRequired[
        "capo_sagemaker.types.is_tracking_server_active.IsTrackingServerActive"
    ]
    """<p>The activity status of a listed tracking server.</p>"""
    mlflow_version: NotRequired["capo_sagemaker.types.mlflow_version.MlflowVersion"]
    """<p>The MLflow version used for a listed tracking server.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrackingServerSummary:
    out: TrackingServerSummary = {}  # type: ignore[typeddict-item]
    if data.get("TrackingServerArn") is not None:
        out["tracking_server_arn"] = data["TrackingServerArn"]
    if data.get("TrackingServerName") is not None:
        out["tracking_server_name"] = data["TrackingServerName"]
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
    if data.get("TrackingServerStatus") is not None:
        import capo_sagemaker.types.tracking_server_status

        out["tracking_server_status"] = (
            capo_sagemaker.types.tracking_server_status._deserialize_aws_json_1_1(
                data["TrackingServerStatus"]
            )
        )
    if data.get("IsActive") is not None:
        import capo_sagemaker.types.is_tracking_server_active

        out["is_active"] = (
            capo_sagemaker.types.is_tracking_server_active._deserialize_aws_json_1_1(
                data["IsActive"]
            )
        )
    if data.get("MlflowVersion") is not None:
        out["mlflow_version"] = data["MlflowVersion"]
    return out
