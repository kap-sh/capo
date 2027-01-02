"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#MemorySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.memory_summary

MemorySummaryList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.memory_summary.MemorySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemorySummaryList:
    import capo_bedrock_agentcore_control.types.memory_summary

    out: MemorySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.memory_summary._deserialize_json(item)
        )
    return out
