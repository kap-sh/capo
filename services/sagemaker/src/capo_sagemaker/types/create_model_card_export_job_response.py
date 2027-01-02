"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateModelCardExportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_card_export_job_arn


class CreateModelCardExportJobResponse(TypedDict, closed=True):
    model_card_export_job_arn: NotRequired[
        "capo_sagemaker.types.model_card_export_job_arn.ModelCardExportJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model card export job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateModelCardExportJobResponse:
    out: CreateModelCardExportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelCardExportJobArn") is not None:
        out["model_card_export_job_arn"] = data["ModelCardExportJobArn"]
    return out
