"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeImageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.image_arn
    import capo_sagemaker.types.image_description
    import capo_sagemaker.types.image_display_name
    import capo_sagemaker.types.image_name
    import capo_sagemaker.types.image_status
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.timestamp


class DescribeImageResponse(TypedDict, closed=True):
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the image was created.</p>"""
    description: NotRequired["capo_sagemaker.types.image_description.ImageDescription"]
    """<p>The description of the image.</p>"""
    display_name: NotRequired[
        "capo_sagemaker.types.image_display_name.ImageDisplayName"
    ]
    """<p>The name of the image as displayed.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>When a create, update, or delete operation fails, the reason for the failure.</p>"""
    image_arn: NotRequired["capo_sagemaker.types.image_arn.ImageArn"]
    """<p>The ARN of the image.</p>"""
    image_name: NotRequired["capo_sagemaker.types.image_name.ImageName"]
    """<p>The name of the image.</p>"""
    image_status: NotRequired["capo_sagemaker.types.image_status.ImageStatus"]
    """<p>The status of the image.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the image was last modified.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The ARN of the IAM role that enables Amazon SageMaker AI to perform tasks on your behalf.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeImageResponse:
    out: DescribeImageResponse = {}  # type: ignore[typeddict-item]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("ImageArn") is not None:
        out["image_arn"] = data["ImageArn"]
    if data.get("ImageName") is not None:
        out["image_name"] = data["ImageName"]
    if data.get("ImageStatus") is not None:
        import capo_sagemaker.types.image_status

        out["image_status"] = (
            capo_sagemaker.types.image_status._deserialize_aws_json_1_1(
                data["ImageStatus"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
