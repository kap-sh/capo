"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStreamSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_stream_summary

IngestionStreamSummaries: TypeAlias = list[
    "capo_opensearch.types.ingestion_stream_summary.IngestionStreamSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IngestionStreamSummaries:
    import capo_opensearch.types.ingestion_stream_summary

    out: IngestionStreamSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearch.types.ingestion_stream_summary._deserialize_json(item)
        )
    return out
