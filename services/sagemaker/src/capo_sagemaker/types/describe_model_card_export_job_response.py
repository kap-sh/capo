"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeModelCardExportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.model_card_export_artifacts
    import capo_sagemaker.types.model_card_export_job_arn
    import capo_sagemaker.types.model_card_export_job_status
    import capo_sagemaker.types.model_card_export_output_config
    import capo_sagemaker.types.timestamp


class DescribeModelCardExportJobResponse(TypedDict, closed=True):
    model_card_export_job_name: NotRequired[
        "capo_sagemaker.types.entity_name.EntityName"
    ]
    """<p>The name of the model card export job to describe.</p>"""
    model_card_export_job_arn: NotRequired[
        "capo_sagemaker.types.model_card_export_job_arn.ModelCardExportJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model card export job.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.model_card_export_job_status.ModelCardExportJobStatus"
    ]
    """<p>The completion status of the model card export job.</p> <ul> <li> <p> <code>InProgress</code>: The model card export job is in progress.</p> </li> <li> <p> <code>Completed</code>: The model card export job is complete.</p> </li> <li> <p> <code>Failed</code>: The model card export job failed. To see the reason for the failure, see the <code>FailureReason</code> field in the response to a <code>DescribeModelCardExportJob</code> call.</p> </li> </ul>"""
    model_card_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name or Amazon Resource Name (ARN) of the model card that the model export job exports.</p>"""
    model_card_version: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The version of the model card that the model export job exports.</p>"""
    output_config: NotRequired[
        "capo_sagemaker.types.model_card_export_output_config.ModelCardExportOutputConfig"
    ]
    """<p>The export output details for the model card.</p>"""
    created_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the model export job was created.</p>"""
    last_modified_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the model export job was last modified.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The failure reason if the model export job fails.</p>"""
    export_artifacts: NotRequired[
        "capo_sagemaker.types.model_card_export_artifacts.ModelCardExportArtifacts"
    ]
    """<p>The exported model card artifacts.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeModelCardExportJobResponse:
    out: DescribeModelCardExportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelCardExportJobName") is not None:
        out["model_card_export_job_name"] = data["ModelCardExportJobName"]
    if data.get("ModelCardExportJobArn") is not None:
        out["model_card_export_job_arn"] = data["ModelCardExportJobArn"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.model_card_export_job_status

        out["status"] = (
            capo_sagemaker.types.model_card_export_job_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("ModelCardName") is not None:
        out["model_card_name"] = data["ModelCardName"]
    if data.get("ModelCardVersion") is not None:
        out["model_card_version"] = data["ModelCardVersion"]
    if data.get("OutputConfig") is not None:
        import capo_sagemaker.types.model_card_export_output_config

        out["output_config"] = (
            capo_sagemaker.types.model_card_export_output_config._deserialize_aws_json_1_1(
                data["OutputConfig"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["created_at"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("LastModifiedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_at"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedAt"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("ExportArtifacts") is not None:
        import capo_sagemaker.types.model_card_export_artifacts

        out["export_artifacts"] = (
            capo_sagemaker.types.model_card_export_artifacts._deserialize_aws_json_1_1(
                data["ExportArtifacts"]
            )
        )
    return out
