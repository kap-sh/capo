"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_index_name
    import capo_opensearch.types.ingestion_job_arn
    import capo_opensearch.types.ingestion_job_id
    import capo_opensearch.types.ingestion_job_name
    import capo_opensearch.types.ingestion_job_status
    import capo_opensearch.types.timestamp


class IngestionJobSummary(TypedDict, closed=True):
    ingestion_job_id: NotRequired[
        "capo_opensearch.types.ingestion_job_id.IngestionJobId"
    ]
    """<p>The unique identifier of the ingestion job.</p>"""
    arn: NotRequired["capo_opensearch.types.ingestion_job_arn.IngestionJobArn"]
    """<p>The Amazon Resource Name (ARN) of the ingestion job.</p>"""
    ingestion_job_name: NotRequired[
        "capo_opensearch.types.ingestion_job_name.IngestionJobName"
    ]
    """<p>The name of the ingestion job.</p>"""
    index_name: NotRequired[
        "capo_opensearch.types.ingestion_index_name.IngestionIndexName"
    ]
    """<p>The name of the index that documents are ingested into.</p>"""
    status: NotRequired["capo_opensearch.types.ingestion_job_status.IngestionJobStatus"]
    """<p>The current lifecycle status of the ingestion job.</p>"""
    created_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The date and time when the ingestion job was created.</p>"""
    updated_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The date and time when the ingestion job was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IngestionJobSummary:
    out: IngestionJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("IngestionJobId") is not None:
        out["ingestion_job_id"] = data["IngestionJobId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("IngestionJobName") is not None:
        out["ingestion_job_name"] = data["IngestionJobName"]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("Status") is not None:
        import capo_opensearch.types.ingestion_job_status

        out["status"] = capo_opensearch.types.ingestion_job_status._deserialize_json(
            data["Status"]
        )
    if data.get("CreatedAt") is not None:
        import capo_opensearch.types.timestamp

        out["created_at"] = capo_opensearch.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_opensearch.types.timestamp

        out["updated_at"] = capo_opensearch.types.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    return out
