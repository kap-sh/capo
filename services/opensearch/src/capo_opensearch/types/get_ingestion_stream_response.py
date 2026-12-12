"""Generated from Smithy shape ``com.amazonaws.opensearch#GetIngestionStreamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_stream_detail


class GetIngestionStreamResponse(TypedDict, closed=True):
    ingestion_stream_detail: NotRequired[
        "capo_opensearch.types.ingestion_stream_detail.IngestionStreamDetail"
    ]
    """<p>Details about the requested ingestion stream.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIngestionStreamResponse) -> dict:
    out: dict = {}
    if "ingestion_stream_detail" in value:
        import capo_opensearch.types.ingestion_stream_detail

        out["IngestionStreamDetail"] = (
            capo_opensearch.types.ingestion_stream_detail.serialize_json(
                value["ingestion_stream_detail"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetIngestionStreamResponse:
    out: GetIngestionStreamResponse = {}  # type: ignore[typeddict-item]
    if data.get("IngestionStreamDetail") is not None:
        import capo_opensearch.types.ingestion_stream_detail

        out["ingestion_stream_detail"] = (
            capo_opensearch.types.ingestion_stream_detail.deserialize_json(
                data["IngestionStreamDetail"]
            )
        )
    return out
