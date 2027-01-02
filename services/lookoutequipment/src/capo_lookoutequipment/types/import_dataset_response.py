"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ImportDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.dataset_arn
    import capo_lookoutequipment.types.dataset_name
    import capo_lookoutequipment.types.dataset_status
    import capo_lookoutequipment.types.ingestion_job_id


class ImportDatasetResponse(TypedDict, closed=True):
    dataset_name: NotRequired["capo_lookoutequipment.types.dataset_name.DatasetName"]
    """<p>The name of the created machine learning dataset.</p>"""
    dataset_arn: NotRequired["capo_lookoutequipment.types.dataset_arn.DatasetArn"]
    """<p>The Amazon Resource Name (ARN) of the dataset that was imported.</p>"""
    status: NotRequired["capo_lookoutequipment.types.dataset_status.DatasetStatus"]
    """<p>The status of the <code>ImportDataset</code> operation.</p>"""
    job_id: NotRequired["capo_lookoutequipment.types.ingestion_job_id.IngestionJobId"]
    """<p>A unique identifier for the job of importing the dataset.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ImportDatasetResponse:
    out: ImportDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasetName") is not None:
        out["dataset_name"] = data["DatasetName"]
    if data.get("DatasetArn") is not None:
        out["dataset_arn"] = data["DatasetArn"]
    if data.get("Status") is not None:
        import capo_lookoutequipment.types.dataset_status

        out["status"] = (
            capo_lookoutequipment.types.dataset_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    return out
