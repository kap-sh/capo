"""Generated from Smithy shape ``com.amazonaws.bedrockagent#QueryGenerationTables``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.query_generation_table

QueryGenerationTables: TypeAlias = list[
    "capo_bedrock_agent.types.query_generation_table.QueryGenerationTable"
]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryGenerationTables) -> list:
    import capo_bedrock_agent.types.query_generation_table

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agent.types.query_generation_table._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> QueryGenerationTables:
    import capo_bedrock_agent.types.query_generation_table

    out: QueryGenerationTables = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.query_generation_table._deserialize_json(item)
        )
    return out
