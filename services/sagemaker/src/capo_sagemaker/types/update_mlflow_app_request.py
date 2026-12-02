"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateMlflowAppRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.access_control_configuration
    import capo_sagemaker.types.account_default_status
    import capo_sagemaker.types.default_domain_id_list
    import capo_sagemaker.types.mlflow_app_arn
    import capo_sagemaker.types.mlflow_app_name
    import capo_sagemaker.types.model_registration_mode
    import capo_sagemaker.types.s3_uri
    import capo_sagemaker.types.weekly_maintenance_window_start


class UpdateMlflowAppRequest(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.mlflow_app_arn.MlflowAppArn"]
    """<p>The ARN of the MLflow App to update.</p>"""
    name: NotRequired["capo_sagemaker.types.mlflow_app_name.MlflowAppName"]
    """<p>The name of the MLflow App to update.</p>"""
    artifact_store_uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The new S3 URI for the general purpose bucket to use as the artifact store for the MLflow App.</p>"""
    model_registration_mode: NotRequired[
        "capo_sagemaker.types.model_registration_mode.ModelRegistrationMode"
    ]
    """<p>Whether to enable or disable automatic registration of new MLflow models to the SageMaker Model Registry. To enable automatic model registration, set this value to <code>AutoModelRegistrationEnabled</code>. To disable automatic model registration, set this value to <code>AutoModelRegistrationDisabled</code>. If not specified, <code>AutomaticModelRegistration</code> defaults to <code>AutoModelRegistrationEnabled</code> </p>"""
    weekly_maintenance_window_start: NotRequired[
        "capo_sagemaker.types.weekly_maintenance_window_start.WeeklyMaintenanceWindowStart"
    ]
    """<p>The new weekly maintenance window start day and time to update. The maintenance window day and time should be in Coordinated Universal Time (UTC) 24-hour standard time. For example: TUE:03:30.</p>"""
    default_domain_id_list: NotRequired[
        "capo_sagemaker.types.default_domain_id_list.DefaultDomainIdList"
    ]
    """<p>List of SageMaker Domain IDs for which this MLflow App is the default.</p>"""
    account_default_status: NotRequired[
        "capo_sagemaker.types.account_default_status.AccountDefaultStatus"
    ]
    """<p>Indicates whether this this MLflow App is the default for the account.</p>"""
    access_control_configuration: NotRequired[
        "capo_sagemaker.types.access_control_configuration.AccessControlConfiguration"
    ]
    """<p>Specifies the fine-grained access control (FGAC) configuration for the MLflow App. Use this parameter to enable or disable FGAC, or to change the Platform Admin. Enable FGAC when you need to control which IAM principals can access specific MLflow resources in the app. If you disable FGAC, the app stops enforcing permissions. If you re-enable FGAC, the app enforces the permissions that you configured before you disabled it.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateMlflowAppRequest) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "name" in value:
        out["Name"] = value["name"]
    if "artifact_store_uri" in value:
        out["ArtifactStoreUri"] = value["artifact_store_uri"]
    if "model_registration_mode" in value:
        import capo_sagemaker.types.model_registration_mode

        out["ModelRegistrationMode"] = (
            capo_sagemaker.types.model_registration_mode.serialize_aws_json_1_1(
                value["model_registration_mode"]
            )
        )
    if "weekly_maintenance_window_start" in value:
        out["WeeklyMaintenanceWindowStart"] = value["weekly_maintenance_window_start"]
    if "default_domain_id_list" in value:
        import capo_sagemaker.types.default_domain_id_list

        out["DefaultDomainIdList"] = (
            capo_sagemaker.types.default_domain_id_list.serialize_aws_json_1_1(
                value["default_domain_id_list"]
            )
        )
    if "account_default_status" in value:
        import capo_sagemaker.types.account_default_status

        out["AccountDefaultStatus"] = (
            capo_sagemaker.types.account_default_status.serialize_aws_json_1_1(
                value["account_default_status"]
            )
        )
    if "access_control_configuration" in value:
        import capo_sagemaker.types.access_control_configuration

        out["AccessControlConfiguration"] = (
            capo_sagemaker.types.access_control_configuration.serialize_aws_json_1_1(
                value["access_control_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateMlflowAppRequest:
    out: UpdateMlflowAppRequest = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ArtifactStoreUri") is not None:
        out["artifact_store_uri"] = data["ArtifactStoreUri"]
    if data.get("ModelRegistrationMode") is not None:
        import capo_sagemaker.types.model_registration_mode

        out["model_registration_mode"] = (
            capo_sagemaker.types.model_registration_mode.deserialize_aws_json_1_1(
                data["ModelRegistrationMode"]
            )
        )
    if data.get("WeeklyMaintenanceWindowStart") is not None:
        out["weekly_maintenance_window_start"] = data["WeeklyMaintenanceWindowStart"]
    if data.get("DefaultDomainIdList") is not None:
        import capo_sagemaker.types.default_domain_id_list

        out["default_domain_id_list"] = (
            capo_sagemaker.types.default_domain_id_list.deserialize_aws_json_1_1(
                data["DefaultDomainIdList"]
            )
        )
    if data.get("AccountDefaultStatus") is not None:
        import capo_sagemaker.types.account_default_status

        out["account_default_status"] = (
            capo_sagemaker.types.account_default_status.deserialize_aws_json_1_1(
                data["AccountDefaultStatus"]
            )
        )
    if data.get("AccessControlConfiguration") is not None:
        import capo_sagemaker.types.access_control_configuration

        out["access_control_configuration"] = (
            capo_sagemaker.types.access_control_configuration.deserialize_aws_json_1_1(
                data["AccessControlConfiguration"]
            )
        )
    return out
