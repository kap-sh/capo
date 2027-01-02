"""Generated from Smithy shape ``com.amazonaws.opensearch#CreateIngestionStreamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_stream_detail


class CreateIngestionStreamResponse(TypedDict, closed=True):
    ingestion_stream_detail: NotRequired[
        "capo_opensearch.types.ingestion_stream_detail.IngestionStreamDetail"
    ]
    """<p>Details about the created ingestion stream.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIngestionStreamResponse:
    out: CreateIngestionStreamResponse = {}  # type: ignore[typeddict-item]
    if data.get("IngestionStreamDetail") is not None:
        import capo_opensearch.types.ingestion_stream_detail

        out["ingestion_stream_detail"] = (
            capo_opensearch.types.ingestion_stream_detail._deserialize_json(
                data["IngestionStreamDetail"]
            )
        )
    return out
