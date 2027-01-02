"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IngestionJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.ingestion_job_summary

IngestionJobSummaries: TypeAlias = list[
    "capo_bedrock_agent.types.ingestion_job_summary.IngestionJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IngestionJobSummaries:
    import capo_bedrock_agent.types.ingestion_job_summary

    out: IngestionJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.ingestion_job_summary._deserialize_json(item)
        )
    return out
