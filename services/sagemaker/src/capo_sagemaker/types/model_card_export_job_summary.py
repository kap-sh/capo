"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelCardExportJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.model_card_export_job_arn
    import capo_sagemaker.types.model_card_export_job_status
    import capo_sagemaker.types.timestamp


class ModelCardExportJobSummary(TypedDict, closed=True):
    model_card_export_job_name: NotRequired[
        "capo_sagemaker.types.entity_name.EntityName"
    ]
    """<p>The name of the model card export job.</p>"""
    model_card_export_job_arn: NotRequired[
        "capo_sagemaker.types.model_card_export_job_arn.ModelCardExportJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model card export job.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.model_card_export_job_status.ModelCardExportJobStatus"
    ]
    """<p>The completion status of the model card export job.</p>"""
    model_card_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the model card that the export job exports.</p>"""
    model_card_version: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The version of the model card that the export job exports.</p>"""
    created_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the model card export job was created.</p>"""
    last_modified_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the model card export job was last modified..</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelCardExportJobSummary:
    out: ModelCardExportJobSummary = {}  # type: ignore[typeddict-item]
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
    return out
