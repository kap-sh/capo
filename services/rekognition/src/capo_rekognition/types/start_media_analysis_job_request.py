"""Generated from Smithy shape ``com.amazonaws.rekognition#StartMediaAnalysisJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.client_request_token
    import capo_rekognition.types.kms_key_id
    import capo_rekognition.types.media_analysis_input
    import capo_rekognition.types.media_analysis_job_name
    import capo_rekognition.types.media_analysis_operations_config
    import capo_rekognition.types.media_analysis_output_config


class StartMediaAnalysisJobRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_rekognition.types.client_request_token.ClientRequestToken"
    ]
    """<p>Idempotency token used to prevent the accidental creation of duplicate versions. If you use the same token with multiple <code>StartMediaAnalysisJobRequest</code> requests, the same response is returned. Use <code>ClientRequestToken</code> to prevent the same request from being processed more than once.</p>"""
    job_name: NotRequired[
        "capo_rekognition.types.media_analysis_job_name.MediaAnalysisJobName"
    ]
    """<p>The name of the job. Does not have to be unique.</p>"""
    operations_config: "capo_rekognition.types.media_analysis_operations_config.MediaAnalysisOperationsConfig"
    """<p>Configuration options for the media analysis job to be created.</p>"""
    input: "capo_rekognition.types.media_analysis_input.MediaAnalysisInput"
    """<p>Input data to be analyzed by the job.</p>"""
    output_config: (
        "capo_rekognition.types.media_analysis_output_config.MediaAnalysisOutputConfig"
    )
    """<p>The Amazon S3 bucket location to store the results.</p>"""
    kms_key_id: NotRequired["capo_rekognition.types.kms_key_id.KmsKeyId"]
    """<p>The identifier of customer managed AWS KMS key (name or ARN). The key is used to encrypt images copied into the service. The key is also used to encrypt results and manifest files written to the output Amazon S3 bucket.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartMediaAnalysisJobRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "job_name" in value:
        out["JobName"] = value["job_name"]
    import capo_rekognition.types.media_analysis_operations_config

    out["OperationsConfig"] = (
        capo_rekognition.types.media_analysis_operations_config._serialize_aws_json_1_1(
            value["operations_config"]
        )
    )
    import capo_rekognition.types.media_analysis_input

    out["Input"] = capo_rekognition.types.media_analysis_input._serialize_aws_json_1_1(
        value["input"]
    )
    import capo_rekognition.types.media_analysis_output_config

    out["OutputConfig"] = (
        capo_rekognition.types.media_analysis_output_config._serialize_aws_json_1_1(
            value["output_config"]
        )
    )
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    return out
