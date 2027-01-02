"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_arn
    import capo_sagemaker.types.app_name
    import capo_sagemaker.types.app_status
    import capo_sagemaker.types.app_type
    import capo_sagemaker.types.boolean
    import capo_sagemaker.types.domain_id
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.feature_status
    import capo_sagemaker.types.resource_spec
    import capo_sagemaker.types.space_name
    import capo_sagemaker.types.studio_lifecycle_config_arn
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.user_profile_name


class DescribeAppResponse(TypedDict, closed=True):
    app_arn: NotRequired["capo_sagemaker.types.app_arn.AppArn"]
    """<p>The Amazon Resource Name (ARN) of the app.</p>"""
    app_type: NotRequired["capo_sagemaker.types.app_type.AppType"]
    """<p>The type of app.</p>"""
    app_name: NotRequired["capo_sagemaker.types.app_name.AppName"]
    """<p>The name of the app.</p>"""
    domain_id: NotRequired["capo_sagemaker.types.domain_id.DomainId"]
    """<p>The domain ID.</p>"""
    user_profile_name: NotRequired[
        "capo_sagemaker.types.user_profile_name.UserProfileName"
    ]
    """<p>The user profile name.</p>"""
    space_name: NotRequired["capo_sagemaker.types.space_name.SpaceName"]
    """<p>The name of the space. If this value is not set, then <code>UserProfileName</code> must be set.</p>"""
    status: NotRequired["capo_sagemaker.types.app_status.AppStatus"]
    """<p>The status.</p>"""
    effective_trusted_identity_propagation_status: NotRequired[
        "capo_sagemaker.types.feature_status.FeatureStatus"
    ]
    """<p>The effective status of Trusted Identity Propagation (TIP) for this application. When enabled, user identities from IAM Identity Center are being propagated through the application to TIP enabled Amazon Web Services services. When disabled, standard IAM role-based access is used. </p>"""
    recovery_mode: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p> Indicates whether the application is launched in recovery mode. </p>"""
    last_health_check_timestamp: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp of the last health check.</p>"""
    last_user_activity_timestamp: NotRequired[
        "capo_sagemaker.types.timestamp.Timestamp"
    ]
    """<p>The timestamp of the last user's activity. <code>LastUserActivityTimestamp</code> is also updated when SageMaker AI performs health checks without user activity. As a result, this value is set to the same value as <code>LastHealthCheckTimestamp</code>.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The creation time of the application.</p> <note> <p>After an application has been shut down for 24 hours, SageMaker AI deletes all metadata for the application. To be considered an update and retain application metadata, applications must be restarted within 24 hours after the previous application has been shut down. After this time window, creation of an application is considered a new application rather than an update of the previous application.</p> </note>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The failure reason.</p>"""
    resource_spec: NotRequired["capo_sagemaker.types.resource_spec.ResourceSpec"]
    """<p>The instance type and the Amazon Resource Name (ARN) of the SageMaker AI image created on the instance.</p>"""
    built_in_lifecycle_config_arn: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_arn.StudioLifecycleConfigArn"
    ]
    """<p>The lifecycle configuration that runs before the default lifecycle configuration</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAppResponse:
    out: DescribeAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppArn") is not None:
        out["app_arn"] = data["AppArn"]
    if data.get("AppType") is not None:
        import capo_sagemaker.types.app_type

        out["app_type"] = capo_sagemaker.types.app_type._deserialize_aws_json_1_1(
            data["AppType"]
        )
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    if data.get("DomainId") is not None:
        out["domain_id"] = data["DomainId"]
    if data.get("UserProfileName") is not None:
        out["user_profile_name"] = data["UserProfileName"]
    if data.get("SpaceName") is not None:
        out["space_name"] = data["SpaceName"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.app_status

        out["status"] = capo_sagemaker.types.app_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("EffectiveTrustedIdentityPropagationStatus") is not None:
        import capo_sagemaker.types.feature_status

        out["effective_trusted_identity_propagation_status"] = (
            capo_sagemaker.types.feature_status._deserialize_aws_json_1_1(
                data["EffectiveTrustedIdentityPropagationStatus"]
            )
        )
    if data.get("RecoveryMode") is not None:
        out["recovery_mode"] = data["RecoveryMode"]
    if data.get("LastHealthCheckTimestamp") is not None:
        import capo_sagemaker.types.timestamp

        out["last_health_check_timestamp"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastHealthCheckTimestamp"]
            )
        )
    if data.get("LastUserActivityTimestamp") is not None:
        import capo_sagemaker.types.timestamp

        out["last_user_activity_timestamp"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastUserActivityTimestamp"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("ResourceSpec") is not None:
        import capo_sagemaker.types.resource_spec

        out["resource_spec"] = (
            capo_sagemaker.types.resource_spec._deserialize_aws_json_1_1(
                data["ResourceSpec"]
            )
        )
    if data.get("BuiltInLifecycleConfigArn") is not None:
        out["built_in_lifecycle_config_arn"] = data["BuiltInLifecycleConfigArn"]
    return out
