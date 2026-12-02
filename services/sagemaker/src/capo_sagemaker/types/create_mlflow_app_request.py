"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateMlflowAppRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.access_control_configuration
    import capo_sagemaker.types.account_default_status
    import capo_sagemaker.types.default_domain_id_list
    import capo_sagemaker.types.kms_key_id
    import capo_sagemaker.types.mlflow_app_name
    import capo_sagemaker.types.model_registration_mode
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.s3_uri
    import capo_sagemaker.types.tag_list
    import capo_sagemaker.types.weekly_maintenance_window_start


class CreateMlflowAppRequest(TypedDict, closed=True):
    name: NotRequired["capo_sagemaker.types.mlflow_app_name.MlflowAppName"]
    """<p>A string identifying the MLflow app name. This string is not part of the tracking server ARN.</p>"""
    artifact_store_uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The S3 URI for a general purpose bucket to use as the MLflow App artifact store.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) for an IAM role in your account that the MLflow App uses to access the artifact store in Amazon S3. The role should have the <code>AmazonS3FullAccess</code> permission.</p>"""
    kms_key_id: NotRequired["capo_sagemaker.types.kms_key_id.KmsKeyId"]
    """<p>The ID of the Amazon Web Services KMS key used to encrypt the data at rest associated with the MLflow App. If you don't specify a value, the MLflow App is not encrypted with a customer-managed key.</p>"""
    access_control_configuration: NotRequired[
        "capo_sagemaker.types.access_control_configuration.AccessControlConfiguration"
    ]
    """<p>Specifies the fine-grained access control (FGAC) configuration for the MLflow App, including whether FGAC is enabled and the Platform Admin. To enable FGAC when you create the app, set <code>Status</code> to <code>ENABLED</code> and specify an <code>AdminPrincipalArn</code>. If you don't specify this parameter, the app doesn't use FGAC.</p>"""
    model_registration_mode: NotRequired[
        "capo_sagemaker.types.model_registration_mode.ModelRegistrationMode"
    ]
    """<p>Whether to enable or disable automatic registration of new MLflow models to the SageMaker Model Registry. To enable automatic model registration, set this value to <code>AutoModelRegistrationEnabled</code>. To disable automatic model registration, set this value to <code>AutoModelRegistrationDisabled</code>. If not specified, <code>AutomaticModelRegistration</code> defaults to <code>AutoModelRegistrationDisabled</code>.</p>"""
    weekly_maintenance_window_start: NotRequired[
        "capo_sagemaker.types.weekly_maintenance_window_start.WeeklyMaintenanceWindowStart"
    ]
    """<p>The day and time of the week in Coordinated Universal Time (UTC) 24-hour standard time that weekly maintenance updates are scheduled. For example: TUE:03:30.</p>"""
    account_default_status: NotRequired[
        "capo_sagemaker.types.account_default_status.AccountDefaultStatus"
    ]
    """<p>Indicates whether this MLflow app is the default for the entire account.</p>"""
    default_domain_id_list: NotRequired[
        "capo_sagemaker.types.default_domain_id_list.DefaultDomainIdList"
    ]
    """<p>List of SageMaker domain IDs for which this MLflow App is used as the default.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>Tags consisting of key-value pairs used to manage metadata for the MLflow App.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateMlflowAppRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "artifact_store_uri" in value:
        out["ArtifactStoreUri"] = value["artifact_store_uri"]
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    if "access_control_configuration" in value:
        import capo_sagemaker.types.access_control_configuration

        out["AccessControlConfiguration"] = (
            capo_sagemaker.types.access_control_configuration.serialize_aws_json_1_1(
                value["access_control_configuration"]
            )
        )
    if "model_registration_mode" in value:
        import capo_sagemaker.types.model_registration_mode

        out["ModelRegistrationMode"] = (
            capo_sagemaker.types.model_registration_mode.serialize_aws_json_1_1(
                value["model_registration_mode"]
            )
        )
    if "weekly_maintenance_window_start" in value:
        out["WeeklyMaintenanceWindowStart"] = value["weekly_maintenance_window_start"]
    if "account_default_status" in value:
        import capo_sagemaker.types.account_default_status

        out["AccountDefaultStatus"] = (
            capo_sagemaker.types.account_default_status.serialize_aws_json_1_1(
                value["account_default_status"]
            )
        )
    if "default_domain_id_list" in value:
        import capo_sagemaker.types.default_domain_id_list

        out["DefaultDomainIdList"] = (
            capo_sagemaker.types.default_domain_id_list.serialize_aws_json_1_1(
                value["default_domain_id_list"]
            )
        )
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateMlflowAppRequest:
    out: CreateMlflowAppRequest = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ArtifactStoreUri") is not None:
        out["artifact_store_uri"] = data["ArtifactStoreUri"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("AccessControlConfiguration") is not None:
        import capo_sagemaker.types.access_control_configuration

        out["access_control_configuration"] = (
            capo_sagemaker.types.access_control_configuration.deserialize_aws_json_1_1(
                data["AccessControlConfiguration"]
            )
        )
    if data.get("ModelRegistrationMode") is not None:
        import capo_sagemaker.types.model_registration_mode

        out["model_registration_mode"] = (
            capo_sagemaker.types.model_registration_mode.deserialize_aws_json_1_1(
                data["ModelRegistrationMode"]
            )
        )
    if data.get("WeeklyMaintenanceWindowStart") is not None:
        out["weekly_maintenance_window_start"] = data["WeeklyMaintenanceWindowStart"]
    if data.get("AccountDefaultStatus") is not None:
        import capo_sagemaker.types.account_default_status

        out["account_default_status"] = (
            capo_sagemaker.types.account_default_status.deserialize_aws_json_1_1(
                data["AccountDefaultStatus"]
            )
        )
    if data.get("DefaultDomainIdList") is not None:
        import capo_sagemaker.types.default_domain_id_list

        out["default_domain_id_list"] = (
            capo_sagemaker.types.default_domain_id_list.deserialize_aws_json_1_1(
                data["DefaultDomainIdList"]
            )
        )
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list.deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
