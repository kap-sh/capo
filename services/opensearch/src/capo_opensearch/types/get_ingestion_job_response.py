"""Generated from Smithy shape ``com.amazonaws.opensearch#GetIngestionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_job_detail


class GetIngestionJobResponse(TypedDict, closed=True):
    ingestion_job_detail: NotRequired[
        "capo_opensearch.types.ingestion_job_detail.IngestionJobDetail"
    ]
    """<p>Details about the requested ingestion job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIngestionJobResponse) -> dict:
    out: dict = {}
    if "ingestion_job_detail" in value:
        import capo_opensearch.types.ingestion_job_detail

        out["IngestionJobDetail"] = (
            capo_opensearch.types.ingestion_job_detail.serialize_json(
                value["ingestion_job_detail"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetIngestionJobResponse:
    out: GetIngestionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("IngestionJobDetail") is not None:
        import capo_opensearch.types.ingestion_job_detail

        out["ingestion_job_detail"] = (
            capo_opensearch.types.ingestion_job_detail.deserialize_json(
                data["IngestionJobDetail"]
            )
        )
    return out
