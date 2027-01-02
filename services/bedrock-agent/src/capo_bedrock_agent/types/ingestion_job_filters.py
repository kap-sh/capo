"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IngestionJobFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.ingestion_job_filter

IngestionJobFilters: TypeAlias = list[
    "capo_bedrock_agent.types.ingestion_job_filter.IngestionJobFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionJobFilters) -> list:
    import capo_bedrock_agent.types.ingestion_job_filter

    out: list = []
    for item in value:
        out.append(capo_bedrock_agent.types.ingestion_job_filter._serialize_json(item))
    return out
