"""Generated from Smithy shape ``com.amazonaws.bedrockagent#StopIngestionJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.id


class StopIngestionJobRequest(TypedDict, closed=True):
    knowledge_base_id: "capo_bedrock_agent.types.id.Id"
    """<p>The unique identifier of the knowledge base for the data ingestion job you want to stop.</p>"""
    data_source_id: "capo_bedrock_agent.types.id.Id"
    """<p>The unique identifier of the data source for the data ingestion job you want to stop.</p>"""
    ingestion_job_id: "capo_bedrock_agent.types.id.Id"
    """<p>The unique identifier of the data ingestion job you want to stop.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopIngestionJobRequest) -> dict:
    out: dict = {}
    return out
