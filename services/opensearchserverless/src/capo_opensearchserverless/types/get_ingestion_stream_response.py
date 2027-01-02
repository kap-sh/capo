"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#GetIngestionStreamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.ingestion_stream_detail


class GetIngestionStreamResponse(TypedDict, closed=True):
    ingestion_stream_detail: NotRequired[
        "capo_opensearchserverless.types.ingestion_stream_detail.IngestionStreamDetail"
    ]
    """<p>Details about the requested ingestion stream.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetIngestionStreamResponse:
    out: GetIngestionStreamResponse = {}  # type: ignore[typeddict-item]
    if data.get("ingestionStreamDetail") is not None:
        import capo_opensearchserverless.types.ingestion_stream_detail

        out["ingestion_stream_detail"] = (
            capo_opensearchserverless.types.ingestion_stream_detail._deserialize_aws_json_1_0(
                data["ingestionStreamDetail"]
            )
        )
    return out
