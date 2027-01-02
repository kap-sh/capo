"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStreamSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_index_name
    import capo_opensearch.types.ingestion_stream_arn
    import capo_opensearch.types.ingestion_stream_id
    import capo_opensearch.types.ingestion_stream_name
    import capo_opensearch.types.ingestion_stream_status
    import capo_opensearch.types.timestamp


class IngestionStreamSummary(TypedDict, closed=True):
    ingestion_stream_id: NotRequired[
        "capo_opensearch.types.ingestion_stream_id.IngestionStreamId"
    ]
    """<p>The unique identifier of the ingestion stream.</p>"""
    arn: NotRequired["capo_opensearch.types.ingestion_stream_arn.IngestionStreamArn"]
    """<p>The Amazon Resource Name (ARN) of the ingestion stream.</p>"""
    ingestion_stream_name: NotRequired[
        "capo_opensearch.types.ingestion_stream_name.IngestionStreamName"
    ]
    """<p>The name of the ingestion stream.</p>"""
    index_name: NotRequired[
        "capo_opensearch.types.ingestion_index_name.IngestionIndexName"
    ]
    """<p>The name of the index that documents are ingested into.</p>"""
    status: NotRequired[
        "capo_opensearch.types.ingestion_stream_status.IngestionStreamStatus"
    ]
    """<p>The current lifecycle status of the ingestion stream.</p>"""
    created_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The date and time when the ingestion stream was created.</p>"""
    updated_at: NotRequired["capo_opensearch.types.timestamp.Timestamp"]
    """<p>The date and time when the ingestion stream was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IngestionStreamSummary:
    out: IngestionStreamSummary = {}  # type: ignore[typeddict-item]
    if data.get("IngestionStreamId") is not None:
        out["ingestion_stream_id"] = data["IngestionStreamId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("IngestionStreamName") is not None:
        out["ingestion_stream_name"] = data["IngestionStreamName"]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("Status") is not None:
        import capo_opensearch.types.ingestion_stream_status

        out["status"] = capo_opensearch.types.ingestion_stream_status._deserialize_json(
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
