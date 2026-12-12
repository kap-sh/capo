"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStreamSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_stream_summary

IngestionStreamSummaries: TypeAlias = list[
    "capo_opensearch.types.ingestion_stream_summary.IngestionStreamSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: IngestionStreamSummaries) -> list:
    import capo_opensearch.types.ingestion_stream_summary

    out: list = []
    for item in value:
        out.append(capo_opensearch.types.ingestion_stream_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> IngestionStreamSummaries:
    import capo_opensearch.types.ingestion_stream_summary

    out: IngestionStreamSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearch.types.ingestion_stream_summary.deserialize_json(item)
        )
    return out
