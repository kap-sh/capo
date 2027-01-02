"""Generated from Smithy shape ``com.amazonaws.sagemaker#AsyncInferenceOutputConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.async_inference_notification_config
    import capo_sagemaker.types.destination_s3_uri
    import capo_sagemaker.types.kms_key_id


class AsyncInferenceOutputConfig(TypedDict, closed=True):
    kms_key_id: NotRequired["capo_sagemaker.types.kms_key_id.KmsKeyId"]
    """<p>The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that SageMaker uses to encrypt the asynchronous inference output in Amazon S3.</p> <p/>"""
    s3_output_path: NotRequired[
        "capo_sagemaker.types.destination_s3_uri.DestinationS3Uri"
    ]
    """<p>The Amazon S3 location to upload inference responses to.</p>"""
    notification_config: NotRequired[
        "capo_sagemaker.types.async_inference_notification_config.AsyncInferenceNotificationConfig"
    ]
    """<p>Specifies the configuration for notifications of inference results for asynchronous inference.</p>"""
    s3_failure_path: NotRequired[
        "capo_sagemaker.types.destination_s3_uri.DestinationS3Uri"
    ]
    """<p>The Amazon S3 location to upload failure inference responses to.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AsyncInferenceOutputConfig) -> dict:
    out: dict = {}
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    if "s3_output_path" in value:
        out["S3OutputPath"] = value["s3_output_path"]
    if "notification_config" in value:
        import capo_sagemaker.types.async_inference_notification_config

        out["NotificationConfig"] = (
            capo_sagemaker.types.async_inference_notification_config._serialize_aws_json_1_1(
                value["notification_config"]
            )
        )
    if "s3_failure_path" in value:
        out["S3FailurePath"] = value["s3_failure_path"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AsyncInferenceOutputConfig:
    out: AsyncInferenceOutputConfig = {}  # type: ignore[typeddict-item]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("S3OutputPath") is not None:
        out["s3_output_path"] = data["S3OutputPath"]
    if data.get("NotificationConfig") is not None:
        import capo_sagemaker.types.async_inference_notification_config

        out["notification_config"] = (
            capo_sagemaker.types.async_inference_notification_config._deserialize_aws_json_1_1(
                data["NotificationConfig"]
            )
        )
    if data.get("S3FailurePath") is not None:
        out["s3_failure_path"] = data["S3FailurePath"]
    return out
