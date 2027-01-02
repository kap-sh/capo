"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeMlflowAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.access_control_configuration
    import capo_sagemaker.types.account_default_status
    import capo_sagemaker.types.default_domain_id_list
    import capo_sagemaker.types.kms_key_id
    import capo_sagemaker.types.maintenance_status
    import capo_sagemaker.types.mlflow_app_arn
    import capo_sagemaker.types.mlflow_app_name
    import capo_sagemaker.types.mlflow_app_status
    import capo_sagemaker.types.mlflow_version
    import capo_sagemaker.types.model_registration_mode
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.s3_uri
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.user_context
    import capo_sagemaker.types.weekly_maintenance_window_start


class DescribeMlflowAppResponse(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.mlflow_app_arn.MlflowAppArn"]
    """<p>The ARN of the MLflow App.</p>"""
    name: NotRequired["capo_sagemaker.types.mlflow_app_name.MlflowAppName"]
    """<p>The name of the MLflow App.</p>"""
    artifact_store_uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The S3 URI of the general purpose bucket used as the MLflow App artifact store.</p>"""
    mlflow_version: NotRequired["capo_sagemaker.types.mlflow_version.MlflowVersion"]
    """<p>The MLflow version used.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) for an IAM role in your account that the MLflow App uses to access the artifact store in Amazon S3.</p>"""
    kms_key_id: NotRequired["capo_sagemaker.types.kms_key_id.KmsKeyId"]
    """<p>The ID of the Amazon Web Services KMS key used to encrypt the data at rest associated with the MLflow App. This field is absent if the MLflow App is not encrypted with a customer-managed key.</p>"""
    access_control_configuration: NotRequired[
        "capo_sagemaker.types.access_control_configuration.AccessControlConfiguration"
    ]
    """<p>Contains the fine-grained access control (FGAC) configuration for the MLflow App, including whether FGAC is enabled and the ARN of the Platform Admin.</p>"""
    status: NotRequired["capo_sagemaker.types.mlflow_app_status.MlflowAppStatus"]
    """<p>The current creation status of the described MLflow App.</p>"""
    model_registration_mode: NotRequired[
        "capo_sagemaker.types.model_registration_mode.ModelRegistrationMode"
    ]
    """<p>Whether automatic registration of new MLflow models to the SageMaker Model Registry is enabled.</p>"""
    account_default_status: NotRequired[
        "capo_sagemaker.types.account_default_status.AccountDefaultStatus"
    ]
    """<p>Indicates whether this MLflow app is the default for the entire account.</p>"""
    default_domain_id_list: NotRequired[
        "capo_sagemaker.types.default_domain_id_list.DefaultDomainIdList"
    ]
    """<p>List of SageMaker Domain IDs for which this MLflow App is the default.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp when the MLflow App was created.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp when the MLflow App was last modified.</p>"""
    last_modified_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    weekly_maintenance_window_start: NotRequired[
        "capo_sagemaker.types.weekly_maintenance_window_start.WeeklyMaintenanceWindowStart"
    ]
    """<p>The day and time of the week when weekly maintenance occurs.</p>"""
    maintenance_status: NotRequired[
        "capo_sagemaker.types.maintenance_status.MaintenanceStatus"
    ]
    """<p>Current maintenance status of the MLflow App.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMlflowAppResponse:
    out: DescribeMlflowAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ArtifactStoreUri") is not None:
        out["artifact_store_uri"] = data["ArtifactStoreUri"]
    if data.get("MlflowVersion") is not None:
        out["mlflow_version"] = data["MlflowVersion"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("AccessControlConfiguration") is not None:
        import capo_sagemaker.types.access_control_configuration

        out["access_control_configuration"] = (
            capo_sagemaker.types.access_control_configuration._deserialize_aws_json_1_1(
                data["AccessControlConfiguration"]
            )
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.mlflow_app_status

        out["status"] = (
            capo_sagemaker.types.mlflow_app_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("ModelRegistrationMode") is not None:
        import capo_sagemaker.types.model_registration_mode

        out["model_registration_mode"] = (
            capo_sagemaker.types.model_registration_mode._deserialize_aws_json_1_1(
                data["ModelRegistrationMode"]
            )
        )
    if data.get("AccountDefaultStatus") is not None:
        import capo_sagemaker.types.account_default_status

        out["account_default_status"] = (
            capo_sagemaker.types.account_default_status._deserialize_aws_json_1_1(
                data["AccountDefaultStatus"]
            )
        )
    if data.get("DefaultDomainIdList") is not None:
        import capo_sagemaker.types.default_domain_id_list

        out["default_domain_id_list"] = (
            capo_sagemaker.types.default_domain_id_list._deserialize_aws_json_1_1(
                data["DefaultDomainIdList"]
            )
        )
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
    if data.get("WeeklyMaintenanceWindowStart") is not None:
        out["weekly_maintenance_window_start"] = data["WeeklyMaintenanceWindowStart"]
    if data.get("MaintenanceStatus") is not None:
        import capo_sagemaker.types.maintenance_status

        out["maintenance_status"] = (
            capo_sagemaker.types.maintenance_status._deserialize_aws_json_1_1(
                data["MaintenanceStatus"]
            )
        )
    return out
