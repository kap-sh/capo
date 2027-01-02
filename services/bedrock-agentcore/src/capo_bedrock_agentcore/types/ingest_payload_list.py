"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#IngestPayloadList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.ingest_payload_type

IngestPayloadList: TypeAlias = list[
    "capo_bedrock_agentcore.types.ingest_payload_type.IngestPayloadType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IngestPayloadList) -> list:
    import capo_bedrock_agentcore.types.ingest_payload_type

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore.types.ingest_payload_type._serialize_json(item)
        )
    return out


def _redact_sensitive(value: IngestPayloadList) -> list[Any]:
    import capo_bedrock_agentcore.types.ingest_payload_type

    return [
        capo_bedrock_agentcore.types.ingest_payload_type._redact_sensitive(item)
        for item in value
    ]
