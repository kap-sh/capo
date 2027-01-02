"""Generated from Smithy shape ``com.amazonaws.personalize#CreateDatasetExportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class CreateDatasetExportJobResponse(TypedDict, closed=True):
    dataset_export_job_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset export job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDatasetExportJobResponse:
    out: CreateDatasetExportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetExportJobArn") is not None:
        out["dataset_export_job_arn"] = data["datasetExportJobArn"]
    return out
