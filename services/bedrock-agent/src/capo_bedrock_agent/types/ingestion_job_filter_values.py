"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IngestionJobFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.ingestion_job_filter_value

IngestionJobFilterValues: TypeAlias = list[
    "capo_bedrock_agent.types.ingestion_job_filter_value.IngestionJobFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionJobFilterValues) -> list:
    return list(value)
