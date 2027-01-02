"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GenerationSourceRecord``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.trace_generation_record


class GenerationSourceRecordTraceGenerationMember(TypedDict, closed=True):
    traceGeneration: (
        "capo_bedrock_agentcore.types.trace_generation_record.TraceGenerationRecord"
    )


GenerationSourceRecord: TypeAlias = (
    GenerationSourceRecordTraceGenerationMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GenerationSourceRecord:
    if data.get("traceGeneration") is not None:
        import capo_bedrock_agentcore.types.trace_generation_record

        return {
            "traceGeneration": capo_bedrock_agentcore.types.trace_generation_record._deserialize_json(
                data["traceGeneration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("GenerationSourceRecord: no recognized variant key")
