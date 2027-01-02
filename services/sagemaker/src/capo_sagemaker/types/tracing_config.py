"""Generated from Smithy shape ``com.amazonaws.sagemaker#TracingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.destination_s3_uri
    import capo_sagemaker.types.enable_tracing
    import capo_sagemaker.types.kms_key_id
    import capo_sagemaker.types.sampling_percentage


class TracingConfig(TypedDict, closed=True):
    enable_tracing: NotRequired["capo_sagemaker.types.enable_tracing.EnableTracing"]
    """<p>Specifies whether tracing is enabled. Set to <code>true</code> to send traces to the log group. If you don't specify <code>TracingConfig</code>, tracing is disabled.</p>"""
    initial_sampling_percentage: NotRequired[
        "capo_sagemaker.types.sampling_percentage.SamplingPercentage"
    ]
    """<p>The percentage of inference requests to trace. Valid values: <code>0</code> to <code>100</code>. With <code>0</code>, SageMaker traces no requests.</p>"""
    large_payload_delivery_s3_uri: NotRequired[
        "capo_sagemaker.types.destination_s3_uri.DestinationS3Uri"
    ]
    """<p>The Amazon S3 URI that SageMaker delivers large request and response payloads of traced requests to. SageMaker truncates payloads larger than 512 KiB in the trace and delivers the full payload to the specified S3 URI. If you don't specify one, only the truncated payload is available.</p>"""
    kms_key_id: NotRequired["capo_sagemaker.types.kms_key_id.KmsKeyId"]
    """<p>The ID or ARN of the Key Management Service key that SageMaker uses to encrypt the payloads that it delivers to <code>LargePayloadDeliveryS3Uri</code>. If you specify a key, you also need to specify <code>LargePayloadDeliveryS3Uri</code>.</p> <p>The <code>KmsKeyId</code> can be any of the following formats, in the endpoint's Region:</p> <ul> <li> <p>Key ID – the unique identifier of the key</p> </li> <li> <p>Key ARN – the Amazon Resource Name (ARN) of the key</p> </li> <li> <p>Alias name – an alias for the key, starting with <code>alias/</code> </p> </li> <li> <p>Alias ARN – the ARN of the alias</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TracingConfig) -> dict:
    out: dict = {}
    if "enable_tracing" in value:
        out["EnableTracing"] = value["enable_tracing"]
    if "initial_sampling_percentage" in value:
        out["InitialSamplingPercentage"] = value["initial_sampling_percentage"]
    if "large_payload_delivery_s3_uri" in value:
        out["LargePayloadDeliveryS3Uri"] = value["large_payload_delivery_s3_uri"]
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> TracingConfig:
    out: TracingConfig = {}  # type: ignore[typeddict-item]
    if data.get("EnableTracing") is not None:
        out["enable_tracing"] = data["EnableTracing"]
    if data.get("InitialSamplingPercentage") is not None:
        out["initial_sampling_percentage"] = data["InitialSamplingPercentage"]
    if data.get("LargePayloadDeliveryS3Uri") is not None:
        out["large_payload_delivery_s3_uri"] = data["LargePayloadDeliveryS3Uri"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    return out
