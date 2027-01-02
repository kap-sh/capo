"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#MemoryRecordsDeleteInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.memory_record_delete_input

MemoryRecordsDeleteInputList: TypeAlias = list[
    "capo_bedrock_agentcore.types.memory_record_delete_input.MemoryRecordDeleteInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MemoryRecordsDeleteInputList) -> list:
    import capo_bedrock_agentcore.types.memory_record_delete_input

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore.types.memory_record_delete_input._serialize_json(
                item
            )
        )
    return out
