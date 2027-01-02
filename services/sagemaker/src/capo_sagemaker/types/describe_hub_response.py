"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeHubResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.hub_arn
    import capo_sagemaker.types.hub_description
    import capo_sagemaker.types.hub_display_name
    import capo_sagemaker.types.hub_name
    import capo_sagemaker.types.hub_s3_storage_config
    import capo_sagemaker.types.hub_search_keyword_list
    import capo_sagemaker.types.hub_security_config
    import capo_sagemaker.types.hub_status
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.user_context


class DescribeHubResponse(TypedDict, closed=True):
    hub_name: NotRequired["capo_sagemaker.types.hub_name.HubName"]
    """<p>The name of the hub.</p>"""
    hub_arn: NotRequired["capo_sagemaker.types.hub_arn.HubArn"]
    """<p>The Amazon Resource Name (ARN) of the hub.</p>"""
    hub_display_name: NotRequired[
        "capo_sagemaker.types.hub_display_name.HubDisplayName"
    ]
    """<p>The display name of the hub.</p>"""
    hub_description: NotRequired["capo_sagemaker.types.hub_description.HubDescription"]
    """<p>A description of the hub.</p>"""
    hub_search_keywords: NotRequired[
        "capo_sagemaker.types.hub_search_keyword_list.HubSearchKeywordList"
    ]
    """<p>The searchable keywords for the hub.</p>"""
    s3_storage_config: NotRequired[
        "capo_sagemaker.types.hub_s3_storage_config.HubS3StorageConfig"
    ]
    """<p>The Amazon S3 storage configuration for the hub.</p>"""
    security_config: NotRequired[
        "capo_sagemaker.types.hub_security_config.HubSecurityConfig"
    ]
    """<p>The security configuration used to protect hub content, including the customer managed key that encrypts it. If the hub uses an Amazon Web Services owned key, the response doesn't include <code>SecurityConfig</code>.</p>"""
    hub_status: NotRequired["capo_sagemaker.types.hub_status.HubStatus"]
    """<p>The status of the hub.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The failure reason if importing hub content failed.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the hub was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the hub was last modified.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    """<p>Information about the user who created the hub.</p>"""
    last_modified_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    """<p>Information about the user who last modified the hub.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeHubResponse:
    out: DescribeHubResponse = {}  # type: ignore[typeddict-item]
    if data.get("HubName") is not None:
        out["hub_name"] = data["HubName"]
    if data.get("HubArn") is not None:
        out["hub_arn"] = data["HubArn"]
    if data.get("HubDisplayName") is not None:
        out["hub_display_name"] = data["HubDisplayName"]
    if data.get("HubDescription") is not None:
        out["hub_description"] = data["HubDescription"]
    if data.get("HubSearchKeywords") is not None:
        import capo_sagemaker.types.hub_search_keyword_list

        out["hub_search_keywords"] = (
            capo_sagemaker.types.hub_search_keyword_list._deserialize_aws_json_1_1(
                data["HubSearchKeywords"]
            )
        )
    if data.get("S3StorageConfig") is not None:
        import capo_sagemaker.types.hub_s3_storage_config

        out["s3_storage_config"] = (
            capo_sagemaker.types.hub_s3_storage_config._deserialize_aws_json_1_1(
                data["S3StorageConfig"]
            )
        )
    if data.get("SecurityConfig") is not None:
        import capo_sagemaker.types.hub_security_config

        out["security_config"] = (
            capo_sagemaker.types.hub_security_config._deserialize_aws_json_1_1(
                data["SecurityConfig"]
            )
        )
    if data.get("HubStatus") is not None:
        import capo_sagemaker.types.hub_status

        out["hub_status"] = capo_sagemaker.types.hub_status._deserialize_aws_json_1_1(
            data["HubStatus"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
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
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("LastModifiedBy") is not None:
        import capo_sagemaker.types.user_context

        out["last_modified_by"] = (
            capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
                data["LastModifiedBy"]
            )
        )
    return out
