"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeMlflowTrackingServerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.account_id
    import capo_sagemaker.types.boolean
    import capo_sagemaker.types.is_tracking_server_active
    import capo_sagemaker.types.mlflow_version
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.s3_uri
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.tracking_server_arn
    import capo_sagemaker.types.tracking_server_maintenance_status
    import capo_sagemaker.types.tracking_server_name
    import capo_sagemaker.types.tracking_server_size
    import capo_sagemaker.types.tracking_server_status
    import capo_sagemaker.types.tracking_server_url
    import capo_sagemaker.types.user_context
    import capo_sagemaker.types.weekly_maintenance_window_start


class DescribeMlflowTrackingServerResponse(TypedDict, closed=True):
    tracking_server_arn: NotRequired[
        "capo_sagemaker.types.tracking_server_arn.TrackingServerArn"
    ]
    """<p>The ARN of the described tracking server.</p>"""
    tracking_server_name: NotRequired[
        "capo_sagemaker.types.tracking_server_name.TrackingServerName"
    ]
    """<p>The name of the described tracking server.</p>"""
    artifact_store_uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The S3 URI of the general purpose bucket used as the MLflow Tracking Server artifact store.</p>"""
    tracking_server_size: NotRequired[
        "capo_sagemaker.types.tracking_server_size.TrackingServerSize"
    ]
    """<p>The size of the described tracking server.</p>"""
    mlflow_version: NotRequired["capo_sagemaker.types.mlflow_version.MlflowVersion"]
    """<p>The MLflow version used for the described tracking server.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) for an IAM role in your account that the described MLflow Tracking Server uses to access the artifact store in Amazon S3.</p>"""
    tracking_server_status: NotRequired[
        "capo_sagemaker.types.tracking_server_status.TrackingServerStatus"
    ]
    """<p>The current creation status of the described MLflow Tracking Server.</p>"""
    tracking_server_maintenance_status: NotRequired[
        "capo_sagemaker.types.tracking_server_maintenance_status.TrackingServerMaintenanceStatus"
    ]
    """<p> The current maintenance status of the described MLflow Tracking Server. </p>"""
    is_active: NotRequired[
        "capo_sagemaker.types.is_tracking_server_active.IsTrackingServerActive"
    ]
    """<p>Whether the described MLflow Tracking Server is currently active.</p>"""
    tracking_server_url: NotRequired[
        "capo_sagemaker.types.tracking_server_url.TrackingServerUrl"
    ]
    """<p>The URL to connect to the MLflow user interface for the described tracking server.</p>"""
    weekly_maintenance_window_start: NotRequired[
        "capo_sagemaker.types.weekly_maintenance_window_start.WeeklyMaintenanceWindowStart"
    ]
    """<p>The day and time of the week when weekly maintenance occurs on the described tracking server.</p>"""
    automatic_model_registration: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>Whether automatic registration of new MLflow models to the SageMaker Model Registry is enabled.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp of when the described MLflow Tracking Server was created.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp of when the described MLflow Tracking Server was last modified.</p>"""
    last_modified_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    s3_bucket_owner_account_id: NotRequired["capo_sagemaker.types.account_id.AccountId"]
    """<p>Expected Amazon Web Services account ID that owns the Amazon S3 bucket for artifact storage.</p>"""
    s3_bucket_owner_verification: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>Whether Amazon S3 Bucket Ownership checks are enabled whenever the tracking server interacts with Amazon Amazon S3.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMlflowTrackingServerResponse:
    out: DescribeMlflowTrackingServerResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrackingServerArn") is not None:
        out["tracking_server_arn"] = data["TrackingServerArn"]
    if data.get("TrackingServerName") is not None:
        out["tracking_server_name"] = data["TrackingServerName"]
    if data.get("ArtifactStoreUri") is not None:
        out["artifact_store_uri"] = data["ArtifactStoreUri"]
    if data.get("TrackingServerSize") is not None:
        import capo_sagemaker.types.tracking_server_size

        out["tracking_server_size"] = (
            capo_sagemaker.types.tracking_server_size._deserialize_aws_json_1_1(
                data["TrackingServerSize"]
            )
        )
    if data.get("MlflowVersion") is not None:
        out["mlflow_version"] = data["MlflowVersion"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("TrackingServerStatus") is not None:
        import capo_sagemaker.types.tracking_server_status

        out["tracking_server_status"] = (
            capo_sagemaker.types.tracking_server_status._deserialize_aws_json_1_1(
                data["TrackingServerStatus"]
            )
        )
    if data.get("TrackingServerMaintenanceStatus") is not None:
        import capo_sagemaker.types.tracking_server_maintenance_status

        out["tracking_server_maintenance_status"] = (
            capo_sagemaker.types.tracking_server_maintenance_status._deserialize_aws_json_1_1(
                data["TrackingServerMaintenanceStatus"]
            )
        )
    if data.get("IsActive") is not None:
        import capo_sagemaker.types.is_tracking_server_active

        out["is_active"] = (
            capo_sagemaker.types.is_tracking_server_active._deserialize_aws_json_1_1(
                data["IsActive"]
            )
        )
    if data.get("TrackingServerUrl") is not None:
        out["tracking_server_url"] = data["TrackingServerUrl"]
    if data.get("WeeklyMaintenanceWindowStart") is not None:
        out["weekly_maintenance_window_start"] = data["WeeklyMaintenanceWindowStart"]
    if data.get("AutomaticModelRegistration") is not None:
        out["automatic_model_registration"] = data["AutomaticModelRegistration"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("LastModifiedBy") is not None:
        import capo_sagemaker.types.user_context

        out["last_modified_by"] = (
            capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
                data["LastModifiedBy"]
            )
        )
    if data.get("S3BucketOwnerAccountId") is not None:
        out["s3_bucket_owner_account_id"] = data["S3BucketOwnerAccountId"]
    if data.get("S3BucketOwnerVerification") is not None:
        out["s3_bucket_owner_verification"] = data["S3BucketOwnerVerification"]
    return out
