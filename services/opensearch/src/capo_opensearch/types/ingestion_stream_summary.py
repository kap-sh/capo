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
def serialize_json(value: IngestionStreamSummary) -> dict:
    out: dict = {}
    if "ingestion_stream_id" in value:
        out["IngestionStreamId"] = value["ingestion_stream_id"]
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "ingestion_stream_name" in value:
        out["IngestionStreamName"] = value["ingestion_stream_name"]
    if "index_name" in value:
        out["IndexName"] = value["index_name"]
    if "status" in value:
        import capo_opensearch.types.ingestion_stream_status

        out["Status"] = capo_opensearch.types.ingestion_stream_status.serialize_json(
            value["status"]
        )
    if "created_at" in value:
        import capo_opensearch.types.timestamp

        out["CreatedAt"] = capo_opensearch.types.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_opensearch.types.timestamp

        out["UpdatedAt"] = capo_opensearch.types.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> IngestionStreamSummary:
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

        out["status"] = capo_opensearch.types.ingestion_stream_status.deserialize_json(
            data["Status"]
        )
    if data.get("CreatedAt") is not None:
        import capo_opensearch.types.timestamp

        out["created_at"] = capo_opensearch.types.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_opensearch.types.timestamp

        out["updated_at"] = capo_opensearch.types.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    return out
