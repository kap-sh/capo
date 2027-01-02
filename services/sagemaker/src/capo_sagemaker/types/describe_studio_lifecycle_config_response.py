"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeStudioLifecycleConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.studio_lifecycle_config_app_type
    import capo_sagemaker.types.studio_lifecycle_config_arn
    import capo_sagemaker.types.studio_lifecycle_config_content
    import capo_sagemaker.types.studio_lifecycle_config_name
    import capo_sagemaker.types.timestamp


class DescribeStudioLifecycleConfigResponse(TypedDict, closed=True):
    studio_lifecycle_config_arn: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_arn.StudioLifecycleConfigArn"
    ]
    """<p>The ARN of the Lifecycle Configuration to describe.</p>"""
    studio_lifecycle_config_name: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_name.StudioLifecycleConfigName"
    ]
    """<p>The name of the Amazon SageMaker AI Studio Lifecycle Configuration that is described.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The creation time of the Amazon SageMaker AI Studio Lifecycle Configuration.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>This value is equivalent to CreationTime because Amazon SageMaker AI Studio Lifecycle Configurations are immutable.</p>"""
    studio_lifecycle_config_content: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_content.StudioLifecycleConfigContent"
    ]
    """<p>The content of your Amazon SageMaker AI Studio Lifecycle Configuration script.</p>"""
    studio_lifecycle_config_app_type: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_app_type.StudioLifecycleConfigAppType"
    ]
    """<p>The App type that the Lifecycle Configuration is attached to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeStudioLifecycleConfigResponse:
    out: DescribeStudioLifecycleConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("StudioLifecycleConfigArn") is not None:
        out["studio_lifecycle_config_arn"] = data["StudioLifecycleConfigArn"]
    if data.get("StudioLifecycleConfigName") is not None:
        out["studio_lifecycle_config_name"] = data["StudioLifecycleConfigName"]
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
    if data.get("StudioLifecycleConfigContent") is not None:
        out["studio_lifecycle_config_content"] = data["StudioLifecycleConfigContent"]
    if data.get("StudioLifecycleConfigAppType") is not None:
        import capo_sagemaker.types.studio_lifecycle_config_app_type

        out["studio_lifecycle_config_app_type"] = (
            capo_sagemaker.types.studio_lifecycle_config_app_type._deserialize_aws_json_1_1(
                data["StudioLifecycleConfigAppType"]
            )
        )
    return out
