"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#StartDataIngestionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.ingestion_job_id
    import capo_lookoutequipment.types.ingestion_job_status


class StartDataIngestionJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_lookoutequipment.types.ingestion_job_id.IngestionJobId"]
    """<p>Indicates the job ID of the data ingestion job. </p>"""
    status: NotRequired[
        "capo_lookoutequipment.types.ingestion_job_status.IngestionJobStatus"
    ]
    """<p>Indicates the status of the <code>StartDataIngestionJob</code> operation. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StartDataIngestionJobResponse:
    out: StartDataIngestionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("Status") is not None:
        import capo_lookoutequipment.types.ingestion_job_status

        out["status"] = (
            capo_lookoutequipment.types.ingestion_job_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    return out
