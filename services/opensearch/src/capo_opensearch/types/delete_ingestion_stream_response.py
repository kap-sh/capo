"""Generated from Smithy shape ``com.amazonaws.opensearch#DeleteIngestionStreamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.ingestion_stream_id
    import capo_opensearch.types.ingestion_stream_name
    import capo_opensearch.types.ingestion_stream_status


class DeleteIngestionStreamResponse(TypedDict, closed=True):
    ingestion_stream_id: NotRequired[
        "capo_opensearch.types.ingestion_stream_id.IngestionStreamId"
    ]
    """<p>The unique identifier of the deleted ingestion stream.</p>"""
    domain_name: NotRequired["capo_opensearch.types.domain_name.DomainName"]
    """<p>The name of the domain that the ingestion stream belonged to.</p>"""
    ingestion_stream_name: NotRequired[
        "capo_opensearch.types.ingestion_stream_name.IngestionStreamName"
    ]
    """<p>The name of the deleted ingestion stream.</p>"""
    status: NotRequired[
        "capo_opensearch.types.ingestion_stream_status.IngestionStreamStatus"
    ]
    """<p>The current status of the ingestion stream.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteIngestionStreamResponse) -> dict:
    out: dict = {}
    if "ingestion_stream_id" in value:
        out["IngestionStreamId"] = value["ingestion_stream_id"]
    if "domain_name" in value:
        out["DomainName"] = value["domain_name"]
    if "ingestion_stream_name" in value:
        out["IngestionStreamName"] = value["ingestion_stream_name"]
    if "status" in value:
        import capo_opensearch.types.ingestion_stream_status

        out["Status"] = capo_opensearch.types.ingestion_stream_status.serialize_json(
            value["status"]
        )
    return out


def deserialize_json(data: dict) -> DeleteIngestionStreamResponse:
    out: DeleteIngestionStreamResponse = {}  # type: ignore[typeddict-item]
    if data.get("IngestionStreamId") is not None:
        out["ingestion_stream_id"] = data["IngestionStreamId"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("IngestionStreamName") is not None:
        out["ingestion_stream_name"] = data["IngestionStreamName"]
    if data.get("Status") is not None:
        import capo_opensearch.types.ingestion_stream_status

        out["status"] = capo_opensearch.types.ingestion_stream_status.deserialize_json(
            data["Status"]
        )
    return out
