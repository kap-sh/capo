"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_network_access_type
    import capo_sagemaker.types.app_security_group_management
    import capo_sagemaker.types.auth_mode
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.default_space_settings
    import capo_sagemaker.types.domain_arn
    import capo_sagemaker.types.domain_id
    import capo_sagemaker.types.domain_name
    import capo_sagemaker.types.domain_settings
    import capo_sagemaker.types.domain_status
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.home_efs_file_system_creation
    import capo_sagemaker.types.kms_key_id
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.resource_id
    import capo_sagemaker.types.security_group_id
    import capo_sagemaker.types.single_sign_on_application_arn
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.string1024
    import capo_sagemaker.types.subnets
    import capo_sagemaker.types.tag_propagation
    import capo_sagemaker.types.user_settings
    import capo_sagemaker.types.vpc_id


class DescribeDomainResponse(TypedDict, closed=True):
    domain_arn: NotRequired["capo_sagemaker.types.domain_arn.DomainArn"]
    """<p>The domain's Amazon Resource Name (ARN).</p>"""
    domain_id: NotRequired["capo_sagemaker.types.domain_id.DomainId"]
    """<p>The domain ID.</p>"""
    domain_name: NotRequired["capo_sagemaker.types.domain_name.DomainName"]
    """<p>The domain name.</p>"""
    home_efs_file_system_id: NotRequired["capo_sagemaker.types.resource_id.ResourceId"]
    """<p>The ID of the Amazon Elastic File System managed by this Domain.</p>"""
    single_sign_on_managed_application_instance_id: NotRequired[
        "capo_sagemaker.types.string256.String256"
    ]
    """<p>The IAM Identity Center managed application instance ID.</p>"""
    single_sign_on_application_arn: NotRequired[
        "capo_sagemaker.types.single_sign_on_application_arn.SingleSignOnApplicationArn"
    ]
    """<p>The ARN of the application managed by SageMaker AI in IAM Identity Center. This value is only returned for domains created after October 1, 2023.</p>"""
    status: NotRequired["capo_sagemaker.types.domain_status.DomainStatus"]
    """<p>The status.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>The creation time.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>The last modified time.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The failure reason.</p>"""
    security_group_id_for_domain_boundary: NotRequired[
        "capo_sagemaker.types.security_group_id.SecurityGroupId"
    ]
    """<p>The ID of the security group that authorizes traffic between the <code>RSessionGateway</code> apps and the <code>RStudioServerPro</code> app.</p>"""
    auth_mode: NotRequired["capo_sagemaker.types.auth_mode.AuthMode"]
    """<p>The domain's authentication mode.</p>"""
    default_user_settings: NotRequired[
        "capo_sagemaker.types.user_settings.UserSettings"
    ]
    """<p>Settings which are applied to UserProfiles in this domain if settings are not explicitly specified in a given UserProfile. </p>"""
    domain_settings: NotRequired["capo_sagemaker.types.domain_settings.DomainSettings"]
    """<p>A collection of <code>Domain</code> settings.</p>"""
    app_network_access_type: NotRequired[
        "capo_sagemaker.types.app_network_access_type.AppNetworkAccessType"
    ]
    """<p>Specifies the VPC used for non-EFS traffic. The default value is <code>PublicInternetOnly</code>.</p> <ul> <li> <p> <code>PublicInternetOnly</code> - Non-EFS traffic is through a VPC managed by Amazon SageMaker AI, which allows direct internet access</p> </li> <li> <p> <code>VpcOnly</code> - All traffic is through the specified VPC and subnets</p> </li> </ul>"""
    home_efs_file_system_kms_key_id: NotRequired[
        "capo_sagemaker.types.kms_key_id.KmsKeyId"
    ]
    """<p>Use <code>KmsKeyId</code>.</p>"""
    subnet_ids: NotRequired["capo_sagemaker.types.subnets.Subnets"]
    """<p>The VPC subnets that the domain uses for communication.</p>"""
    url: NotRequired["capo_sagemaker.types.string1024.String1024"]
    """<p>The domain's URL.</p>"""
    vpc_id: NotRequired["capo_sagemaker.types.vpc_id.VpcId"]
    """<p>The ID of the Amazon Virtual Private Cloud (VPC) that the domain uses for communication.</p>"""
    kms_key_id: NotRequired["capo_sagemaker.types.kms_key_id.KmsKeyId"]
    """<p>The Amazon Web Services KMS customer managed key used to encrypt the EFS volume attached to the domain.</p>"""
    app_security_group_management: NotRequired[
        "capo_sagemaker.types.app_security_group_management.AppSecurityGroupManagement"
    ]
    """<p>The entity that creates and manages the required security groups for inter-app communication in <code>VPCOnly</code> mode. Required when <code>CreateDomain.AppNetworkAccessType</code> is <code>VPCOnly</code> and <code>DomainSettings.RStudioServerProDomainSettings.DomainExecutionRoleArn</code> is provided.</p>"""
    home_efs_file_system_creation: NotRequired[
        "capo_sagemaker.types.home_efs_file_system_creation.HomeEfsFileSystemCreation"
    ]
    """<p>Indicates whether a home EFS file system is created for the domain.</p>"""
    tag_propagation: NotRequired["capo_sagemaker.types.tag_propagation.TagPropagation"]
    """<p>Indicates whether custom tag propagation is supported for the domain.</p>"""
    default_space_settings: NotRequired[
        "capo_sagemaker.types.default_space_settings.DefaultSpaceSettings"
    ]
    """<p>The default settings for shared spaces that users create in the domain.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDomainResponse:
    out: DescribeDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainArn") is not None:
        out["domain_arn"] = data["DomainArn"]
    if data.get("DomainId") is not None:
        out["domain_id"] = data["DomainId"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("HomeEfsFileSystemId") is not None:
        out["home_efs_file_system_id"] = data["HomeEfsFileSystemId"]
    if data.get("SingleSignOnManagedApplicationInstanceId") is not None:
        out["single_sign_on_managed_application_instance_id"] = data[
            "SingleSignOnManagedApplicationInstanceId"
        ]
    if data.get("SingleSignOnApplicationArn") is not None:
        out["single_sign_on_application_arn"] = data["SingleSignOnApplicationArn"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.domain_status

        out["status"] = capo_sagemaker.types.domain_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("SecurityGroupIdForDomainBoundary") is not None:
        out["security_group_id_for_domain_boundary"] = data[
            "SecurityGroupIdForDomainBoundary"
        ]
    if data.get("AuthMode") is not None:
        import capo_sagemaker.types.auth_mode

        out["auth_mode"] = capo_sagemaker.types.auth_mode._deserialize_aws_json_1_1(
            data["AuthMode"]
        )
    if data.get("DefaultUserSettings") is not None:
        import capo_sagemaker.types.user_settings

        out["default_user_settings"] = (
            capo_sagemaker.types.user_settings._deserialize_aws_json_1_1(
                data["DefaultUserSettings"]
            )
        )
    if data.get("DomainSettings") is not None:
        import capo_sagemaker.types.domain_settings

        out["domain_settings"] = (
            capo_sagemaker.types.domain_settings._deserialize_aws_json_1_1(
                data["DomainSettings"]
            )
        )
    if data.get("AppNetworkAccessType") is not None:
        import capo_sagemaker.types.app_network_access_type

        out["app_network_access_type"] = (
            capo_sagemaker.types.app_network_access_type._deserialize_aws_json_1_1(
                data["AppNetworkAccessType"]
            )
        )
    if data.get("HomeEfsFileSystemKmsKeyId") is not None:
        out["home_efs_file_system_kms_key_id"] = data["HomeEfsFileSystemKmsKeyId"]
    if data.get("SubnetIds") is not None:
        import capo_sagemaker.types.subnets

        out["subnet_ids"] = capo_sagemaker.types.subnets._deserialize_aws_json_1_1(
            data["SubnetIds"]
        )
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("AppSecurityGroupManagement") is not None:
        import capo_sagemaker.types.app_security_group_management

        out["app_security_group_management"] = (
            capo_sagemaker.types.app_security_group_management._deserialize_aws_json_1_1(
                data["AppSecurityGroupManagement"]
            )
        )
    if data.get("HomeEfsFileSystemCreation") is not None:
        import capo_sagemaker.types.home_efs_file_system_creation

        out["home_efs_file_system_creation"] = (
            capo_sagemaker.types.home_efs_file_system_creation._deserialize_aws_json_1_1(
                data["HomeEfsFileSystemCreation"]
            )
        )
    if data.get("TagPropagation") is not None:
        import capo_sagemaker.types.tag_propagation

        out["tag_propagation"] = (
            capo_sagemaker.types.tag_propagation._deserialize_aws_json_1_1(
                data["TagPropagation"]
            )
        )
    if data.get("DefaultSpaceSettings") is not None:
        import capo_sagemaker.types.default_space_settings

        out["default_space_settings"] = (
            capo_sagemaker.types.default_space_settings._deserialize_aws_json_1_1(
                data["DefaultSpaceSettings"]
            )
        )
    return out
