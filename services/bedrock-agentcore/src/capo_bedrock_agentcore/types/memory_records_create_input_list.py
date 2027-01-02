"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#MemoryRecordsCreateInputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.memory_record_create_input

MemoryRecordsCreateInputList: TypeAlias = list[
    "capo_bedrock_agentcore.types.memory_record_create_input.MemoryRecordCreateInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MemoryRecordsCreateInputList) -> list:
    import capo_bedrock_agentcore.types.memory_record_create_input

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore.types.memory_record_create_input._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: MemoryRecordsCreateInputList) -> list[Any]:
    import capo_bedrock_agentcore.types.memory_record_create_input

    return [
        capo_bedrock_agentcore.types.memory_record_create_input._redact_sensitive(item)
        for item in value
    ]
