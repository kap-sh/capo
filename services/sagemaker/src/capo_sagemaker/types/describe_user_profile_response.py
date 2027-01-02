"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeUserProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.domain_id
    import capo_sagemaker.types.efs_uid
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.single_sign_on_user_identifier
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.user_profile_arn
    import capo_sagemaker.types.user_profile_name
    import capo_sagemaker.types.user_profile_status
    import capo_sagemaker.types.user_settings


class DescribeUserProfileResponse(TypedDict, closed=True):
    domain_id: NotRequired["capo_sagemaker.types.domain_id.DomainId"]
    """<p>The ID of the domain that contains the profile.</p>"""
    user_profile_arn: NotRequired[
        "capo_sagemaker.types.user_profile_arn.UserProfileArn"
    ]
    """<p>The user profile Amazon Resource Name (ARN).</p>"""
    user_profile_name: NotRequired[
        "capo_sagemaker.types.user_profile_name.UserProfileName"
    ]
    """<p>The user profile name.</p>"""
    home_efs_file_system_uid: NotRequired["capo_sagemaker.types.efs_uid.EfsUid"]
    """<p>The ID of the user's profile in the Amazon Elastic File System volume.</p>"""
    status: NotRequired["capo_sagemaker.types.user_profile_status.UserProfileStatus"]
    """<p>The status.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>The last modified time.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>The creation time.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The failure reason.</p>"""
    single_sign_on_user_identifier: NotRequired[
        "capo_sagemaker.types.single_sign_on_user_identifier.SingleSignOnUserIdentifier"
    ]
    """<p>The IAM Identity Center user identifier.</p>"""
    single_sign_on_user_value: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The IAM Identity Center user value.</p>"""
    user_settings: NotRequired["capo_sagemaker.types.user_settings.UserSettings"]
    """<p>A collection of settings.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeUserProfileResponse:
    out: DescribeUserProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainId") is not None:
        out["domain_id"] = data["DomainId"]
    if data.get("UserProfileArn") is not None:
        out["user_profile_arn"] = data["UserProfileArn"]
    if data.get("UserProfileName") is not None:
        out["user_profile_name"] = data["UserProfileName"]
    if data.get("HomeEfsFileSystemUid") is not None:
        out["home_efs_file_system_uid"] = data["HomeEfsFileSystemUid"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.user_profile_status

        out["status"] = (
            capo_sagemaker.types.user_profile_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("SingleSignOnUserIdentifier") is not None:
        out["single_sign_on_user_identifier"] = data["SingleSignOnUserIdentifier"]
    if data.get("SingleSignOnUserValue") is not None:
        out["single_sign_on_user_value"] = data["SingleSignOnUserValue"]
    if data.get("UserSettings") is not None:
        import capo_sagemaker.types.user_settings

        out["user_settings"] = (
            capo_sagemaker.types.user_settings._deserialize_aws_json_1_1(
                data["UserSettings"]
            )
        )
    return out
