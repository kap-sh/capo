"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#MemoryRecordMetadataMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.memory_record_metadata_value
    import capo_bedrock_agentcore.types.metadata_key

MemoryRecordMetadataMap: TypeAlias = dict[
    "capo_bedrock_agentcore.types.metadata_key.MetadataKey",
    "capo_bedrock_agentcore.types.memory_record_metadata_value.MemoryRecordMetadataValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MemoryRecordMetadataMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_bedrock_agentcore.types.memory_record_metadata_value

        out[key] = (
            capo_bedrock_agentcore.types.memory_record_metadata_value._serialize_json(
                value
            )
        )
    return out


def _deserialize_json(data: dict) -> MemoryRecordMetadataMap:
    out: MemoryRecordMetadataMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agentcore.types.memory_record_metadata_value

        out[key] = (
            capo_bedrock_agentcore.types.memory_record_metadata_value._deserialize_json(
                value
            )
        )
    return out
