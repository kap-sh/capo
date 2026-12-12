"""Generated from Smithy shape ``com.amazonaws.opensearch#CancelIngestionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.ingestion_job_id
    import capo_opensearch.types.ingestion_job_name
    import capo_opensearch.types.ingestion_job_status


class CancelIngestionJobResponse(TypedDict, closed=True):
    ingestion_job_id: NotRequired[
        "capo_opensearch.types.ingestion_job_id.IngestionJobId"
    ]
    """<p>The unique identifier of the cancelled ingestion job.</p>"""
    domain_name: NotRequired["capo_opensearch.types.domain_name.DomainName"]
    """<p>The name of the domain that the ingestion job belongs to.</p>"""
    ingestion_job_name: NotRequired[
        "capo_opensearch.types.ingestion_job_name.IngestionJobName"
    ]
    """<p>The name of the cancelled ingestion job.</p>"""
    status: NotRequired["capo_opensearch.types.ingestion_job_status.IngestionJobStatus"]
    """<p>The current status of the ingestion job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelIngestionJobResponse) -> dict:
    out: dict = {}
    if "ingestion_job_id" in value:
        out["IngestionJobId"] = value["ingestion_job_id"]
    if "domain_name" in value:
        out["DomainName"] = value["domain_name"]
    if "ingestion_job_name" in value:
        out["IngestionJobName"] = value["ingestion_job_name"]
    if "status" in value:
        import capo_opensearch.types.ingestion_job_status

        out["Status"] = capo_opensearch.types.ingestion_job_status.serialize_json(
            value["status"]
        )
    return out


def deserialize_json(data: dict) -> CancelIngestionJobResponse:
    out: CancelIngestionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("IngestionJobId") is not None:
        out["ingestion_job_id"] = data["IngestionJobId"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("IngestionJobName") is not None:
        out["ingestion_job_name"] = data["IngestionJobName"]
    if data.get("Status") is not None:
        import capo_opensearch.types.ingestion_job_status

        out["status"] = capo_opensearch.types.ingestion_job_status.deserialize_json(
            data["Status"]
        )
    return out
