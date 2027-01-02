"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringS3Output``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_s3_uri
    import capo_sagemaker.types.processing_local_path
    import capo_sagemaker.types.processing_s3_upload_mode


class MonitoringS3Output(TypedDict, closed=True):
    s3_uri: NotRequired["capo_sagemaker.types.monitoring_s3_uri.MonitoringS3Uri"]
    """<p>A URI that identifies the Amazon S3 storage location where Amazon SageMaker AI saves the results of a monitoring job.</p>"""
    local_path: NotRequired[
        "capo_sagemaker.types.processing_local_path.ProcessingLocalPath"
    ]
    """<p>The local path to the Amazon S3 storage location where Amazon SageMaker AI saves the results of a monitoring job. LocalPath is an absolute path for the output data.</p>"""
    s3_upload_mode: NotRequired[
        "capo_sagemaker.types.processing_s3_upload_mode.ProcessingS3UploadMode"
    ]
    """<p>Whether to upload the results of the monitoring job continuously or after the job completes.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonitoringS3Output) -> dict:
    out: dict = {}
    if "s3_uri" in value:
        out["S3Uri"] = value["s3_uri"]
    if "local_path" in value:
        out["LocalPath"] = value["local_path"]
    if "s3_upload_mode" in value:
        import capo_sagemaker.types.processing_s3_upload_mode

        out["S3UploadMode"] = (
            capo_sagemaker.types.processing_s3_upload_mode._serialize_aws_json_1_1(
                value["s3_upload_mode"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> MonitoringS3Output:
    out: MonitoringS3Output = {}  # type: ignore[typeddict-item]
    if data.get("S3Uri") is not None:
        out["s3_uri"] = data["S3Uri"]
    if data.get("LocalPath") is not None:
        out["local_path"] = data["LocalPath"]
    if data.get("S3UploadMode") is not None:
        import capo_sagemaker.types.processing_s3_upload_mode

        out["s3_upload_mode"] = (
            capo_sagemaker.types.processing_s3_upload_mode._deserialize_aws_json_1_1(
                data["S3UploadMode"]
            )
        )
    return out
