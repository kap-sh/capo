"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#DeleteIngestionStreamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.client_token
    import capo_opensearchserverless.types.collection_id
    import capo_opensearchserverless.types.ingestion_stream_id


class DeleteIngestionStreamRequest(TypedDict, closed=True):
    collection_id: "capo_opensearchserverless.types.collection_id.CollectionId"
    """<p>The unique identifier of the collection that the ingestion stream belongs to.</p>"""
    ingestion_stream_id: (
        "capo_opensearchserverless.types.ingestion_stream_id.IngestionStreamId"
    )
    """<p>The unique identifier of the ingestion stream to delete.</p>"""
    client_token: NotRequired[
        "capo_opensearchserverless.types.client_token.ClientToken"
    ]
    """<p>Unique, case-sensitive identifier to ensure idempotency of the request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteIngestionStreamRequest) -> dict:
    out: dict = {}
    out["collectionId"] = value["collection_id"]
    out["ingestionStreamId"] = value["ingestion_stream_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
