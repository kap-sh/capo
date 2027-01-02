"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribePartnerAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.available_upgrade
    import capo_sagemaker.types.boolean
    import capo_sagemaker.types.error_info
    import capo_sagemaker.types.idc_config_output
    import capo_sagemaker.types.kms_key_id
    import capo_sagemaker.types.non_empty_string64
    import capo_sagemaker.types.partner_app_arn
    import capo_sagemaker.types.partner_app_auth_type
    import capo_sagemaker.types.partner_app_config
    import capo_sagemaker.types.partner_app_maintenance_config
    import capo_sagemaker.types.partner_app_name
    import capo_sagemaker.types.partner_app_status
    import capo_sagemaker.types.partner_app_type
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.string2048
    import capo_sagemaker.types.timestamp


class DescribePartnerAppResponse(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.partner_app_arn.PartnerAppArn"]
    """<p>The ARN of the SageMaker Partner AI App that was described.</p>"""
    name: NotRequired["capo_sagemaker.types.partner_app_name.PartnerAppName"]
    """<p>The name of the SageMaker Partner AI App.</p>"""
    type: NotRequired["capo_sagemaker.types.partner_app_type.PartnerAppType"]
    """<p>The type of SageMaker Partner AI App. Must be one of the following: <code>lakera-guard</code>, <code>comet</code>, <code>deepchecks-llm-evaluation</code>, or <code>fiddler</code>.</p>"""
    status: NotRequired["capo_sagemaker.types.partner_app_status.PartnerAppStatus"]
    """<p>The status of the SageMaker Partner AI App.</p> <ul> <li> <p>Creating: SageMaker AI is creating the partner AI app. The partner AI app is not available during creation.</p> </li> <li> <p>Updating: SageMaker AI is updating the partner AI app. The partner AI app is not available when updating.</p> </li> <li> <p>Deleting: SageMaker AI is deleting the partner AI app. The partner AI app is not available during deletion.</p> </li> <li> <p>Available: The partner AI app is provisioned and accessible.</p> </li> <li> <p>Failed: The partner AI app is in a failed state and isn't available. SageMaker AI is investigating the issue. For further guidance, contact Amazon Web Services Support.</p> </li> <li> <p>UpdateFailed: The partner AI app couldn't be updated but is available.</p> </li> <li> <p>Deleted: The partner AI app is permanently deleted and not available.</p> </li> </ul>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time that the SageMaker Partner AI App was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time that the SageMaker Partner AI App was last modified.</p>"""
    execution_role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The ARN of the IAM role associated with the SageMaker Partner AI App.</p>"""
    kms_key_id: NotRequired["capo_sagemaker.types.kms_key_id.KmsKeyId"]
    """<p>The Amazon Web Services KMS customer managed key used to encrypt the data at rest associated with SageMaker Partner AI Apps.</p>"""
    base_url: NotRequired["capo_sagemaker.types.string2048.String2048"]
    """<p>The URL of the SageMaker Partner AI App that the Application SDK uses to support in-app calls for the user.</p>"""
    maintenance_config: NotRequired[
        "capo_sagemaker.types.partner_app_maintenance_config.PartnerAppMaintenanceConfig"
    ]
    """<p>Maintenance configuration settings for the SageMaker Partner AI App.</p>"""
    tier: NotRequired["capo_sagemaker.types.non_empty_string64.NonEmptyString64"]
    """<p>The instance type and size of the cluster attached to the SageMaker Partner AI App.</p>"""
    version: NotRequired["capo_sagemaker.types.non_empty_string64.NonEmptyString64"]
    """<p>The version of the SageMaker Partner AI App.</p>"""
    application_config: NotRequired[
        "capo_sagemaker.types.partner_app_config.PartnerAppConfig"
    ]
    """<p>Configuration settings for the SageMaker Partner AI App.</p>"""
    auth_type: NotRequired[
        "capo_sagemaker.types.partner_app_auth_type.PartnerAppAuthType"
    ]
    """<p>The authorization type that users use to access the SageMaker Partner AI App. Valid values:</p> <ul> <li> <p> <code>IAM</code>: Users access the SageMaker Partner AI App with their Amazon Web Services IAM identity.</p> </li> <li> <p> <code>IDC</code>: Users access the SageMaker Partner AI App with their Amazon Web Services IAM Identity Center identity.</p> </li> </ul>"""
    enable_iam_session_based_identity: NotRequired[
        "capo_sagemaker.types.boolean.Boolean"
    ]
    """<p>When set to <code>TRUE</code>, the SageMaker Partner AI App sets the Amazon Web Services IAM session name or the authenticated IAM user as the identity of the SageMaker Partner AI App user.</p>"""
    error: NotRequired["capo_sagemaker.types.error_info.ErrorInfo"]
    """<p>This is an error field object that contains the error code and the reason for an operation failure.</p>"""
    enable_auto_minor_version_upgrade: NotRequired[
        "capo_sagemaker.types.boolean.Boolean"
    ]
    """<p>Indicates whether the SageMaker Partner AI App is configured for automatic minor version upgrades during scheduled maintenance windows.</p>"""
    current_version_eol_date: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The end-of-life date for the current version of the SageMaker Partner AI App.</p>"""
    available_upgrade: NotRequired[
        "capo_sagemaker.types.available_upgrade.AvailableUpgrade"
    ]
    """<p>A map of available minor version upgrades for the SageMaker Partner AI App. The key is the semantic version number, and the value is a list of release notes for that version. A null value indicates no upgrades are available.</p>"""
    idc_config: NotRequired["capo_sagemaker.types.idc_config_output.IdcConfigOutput"]
    """<p>Contains the Amazon Web Services IAM Identity Center configuration for the SageMaker Partner AI App, including the Identity Center instance and the Identity Center application that SageMaker creates for the app. The service returns this field for apps that use <code>IDC</code> authorization.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePartnerAppResponse:
    out: DescribePartnerAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_sagemaker.types.partner_app_type

        out["type"] = capo_sagemaker.types.partner_app_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.partner_app_status

        out["status"] = (
            capo_sagemaker.types.partner_app_status._deserialize_aws_json_1_1(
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
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("BaseUrl") is not None:
        out["base_url"] = data["BaseUrl"]
    if data.get("MaintenanceConfig") is not None:
        import capo_sagemaker.types.partner_app_maintenance_config

        out["maintenance_config"] = (
            capo_sagemaker.types.partner_app_maintenance_config._deserialize_aws_json_1_1(
                data["MaintenanceConfig"]
            )
        )
    if data.get("Tier") is not None:
        out["tier"] = data["Tier"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("ApplicationConfig") is not None:
        import capo_sagemaker.types.partner_app_config

        out["application_config"] = (
            capo_sagemaker.types.partner_app_config._deserialize_aws_json_1_1(
                data["ApplicationConfig"]
            )
        )
    if data.get("AuthType") is not None:
        import capo_sagemaker.types.partner_app_auth_type

        out["auth_type"] = (
            capo_sagemaker.types.partner_app_auth_type._deserialize_aws_json_1_1(
                data["AuthType"]
            )
        )
    if data.get("EnableIamSessionBasedIdentity") is not None:
        out["enable_iam_session_based_identity"] = data["EnableIamSessionBasedIdentity"]
    if data.get("Error") is not None:
        import capo_sagemaker.types.error_info

        out["error"] = capo_sagemaker.types.error_info._deserialize_aws_json_1_1(
            data["Error"]
        )
    if data.get("EnableAutoMinorVersionUpgrade") is not None:
        out["enable_auto_minor_version_upgrade"] = data["EnableAutoMinorVersionUpgrade"]
    if data.get("CurrentVersionEolDate") is not None:
        import capo_sagemaker.types.timestamp

        out["current_version_eol_date"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["CurrentVersionEolDate"]
            )
        )
    if data.get("AvailableUpgrade") is not None:
        import capo_sagemaker.types.available_upgrade

        out["available_upgrade"] = (
            capo_sagemaker.types.available_upgrade._deserialize_aws_json_1_1(
                data["AvailableUpgrade"]
            )
        )
    if data.get("IdcConfig") is not None:
        import capo_sagemaker.types.idc_config_output

        out["idc_config"] = (
            capo_sagemaker.types.idc_config_output._deserialize_aws_json_1_1(
                data["IdcConfig"]
            )
        )
    return out
