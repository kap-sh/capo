"""Generated from Smithy shape ``com.amazonaws.sagemaker#ImageVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.image_arn
    import capo_sagemaker.types.image_version_arn
    import capo_sagemaker.types.image_version_number
    import capo_sagemaker.types.image_version_status
    import capo_sagemaker.types.timestamp


class ImageVersion(TypedDict, closed=True):
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the version was created.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>When a create or delete operation fails, the reason for the failure.</p>"""
    image_arn: NotRequired["capo_sagemaker.types.image_arn.ImageArn"]
    """<p>The ARN of the image the version is based on.</p>"""
    image_version_arn: NotRequired[
        "capo_sagemaker.types.image_version_arn.ImageVersionArn"
    ]
    """<p>The ARN of the version.</p>"""
    image_version_status: NotRequired[
        "capo_sagemaker.types.image_version_status.ImageVersionStatus"
    ]
    """<p>The status of the version.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the version was last modified.</p>"""
    version: NotRequired["capo_sagemaker.types.image_version_number.ImageVersionNumber"]
    """<p>The version number.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageVersion:
    out: ImageVersion = {}  # type: ignore[typeddict-item]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("ImageArn") is not None:
        out["image_arn"] = data["ImageArn"]
    if data.get("ImageVersionArn") is not None:
        out["image_version_arn"] = data["ImageVersionArn"]
    if data.get("ImageVersionStatus") is not None:
        import capo_sagemaker.types.image_version_status

        out["image_version_status"] = (
            capo_sagemaker.types.image_version_status._deserialize_aws_json_1_1(
                data["ImageVersionStatus"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
