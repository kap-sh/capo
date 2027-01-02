"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ExtractionJobMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.extraction_job_metadata

ExtractionJobMetadataList: TypeAlias = list[
    "capo_bedrock_agentcore.types.extraction_job_metadata.ExtractionJobMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExtractionJobMetadataList:
    import capo_bedrock_agentcore.types.extraction_job_metadata

    out: ExtractionJobMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.extraction_job_metadata._deserialize_json(item)
        )
    return out
