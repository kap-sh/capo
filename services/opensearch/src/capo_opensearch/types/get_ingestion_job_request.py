"""Generated from Smithy shape ``com.amazonaws.opensearch#GetIngestionJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.ingestion_job_id


class GetIngestionJobRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the domain that the ingestion job belongs to.</p>"""
    ingestion_job_id: "capo_opensearch.types.ingestion_job_id.IngestionJobId"
    """<p>The unique identifier of the ingestion job to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIngestionJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetIngestionJobRequest:
    out: GetIngestionJobRequest = {}  # type: ignore[typeddict-item]
    return out
