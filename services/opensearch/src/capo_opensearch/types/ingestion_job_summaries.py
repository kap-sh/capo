"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_job_summary

IngestionJobSummaries: TypeAlias = list[
    "capo_opensearch.types.ingestion_job_summary.IngestionJobSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: IngestionJobSummaries) -> list:
    import capo_opensearch.types.ingestion_job_summary

    out: list = []
    for item in value:
        out.append(capo_opensearch.types.ingestion_job_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> IngestionJobSummaries:
    import capo_opensearch.types.ingestion_job_summary

    out: IngestionJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.ingestion_job_summary.deserialize_json(item))
    return out
