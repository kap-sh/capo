"""Generated from Smithy shape ``com.amazonaws.opensearch#DeleteIngestionStreamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.ingestion_stream_id


class DeleteIngestionStreamRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the domain that the ingestion stream belongs to.</p>"""
    ingestion_stream_id: "capo_opensearch.types.ingestion_stream_id.IngestionStreamId"
    """<p>The unique identifier of the ingestion stream to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteIngestionStreamRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteIngestionStreamRequest:
    out: DeleteIngestionStreamRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("IngestionStreamId") is not None:
        out["ingestion_stream_id"] = data["IngestionStreamId"]
    else:
        out["ingestion_stream_id"] = ""
    return out
