"""Generated from Smithy shape ``com.amazonaws.bedrockagent#GetIngestionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agent.types.ingestion_job


class GetIngestionJobResponse(TypedDict, closed=True):
    ingestion_job: "capo_bedrock_agent.types.ingestion_job.IngestionJob"
    """<p>Contains details about the data ingestion job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIngestionJobResponse:
    out: GetIngestionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ingestionJob") is not None:
        import capo_bedrock_agent.types.ingestion_job

        out["ingestion_job"] = capo_bedrock_agent.types.ingestion_job._deserialize_json(
            data["ingestionJob"]
        )
    else:
        raise DeserializationError("GetIngestionJobResponse.ingestion_job required")
    return out
