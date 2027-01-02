"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#MemoryStrategyList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.memory_strategy

MemoryStrategyList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.memory_strategy.MemoryStrategy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemoryStrategyList:
    import capo_bedrock_agentcore_control.types.memory_strategy

    out: MemoryStrategyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.memory_strategy._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: MemoryStrategyList) -> list[Any]:
    import capo_bedrock_agentcore_control.types.memory_strategy

    return [
        capo_bedrock_agentcore_control.types.memory_strategy._redact_sensitive(item)
        for item in value
    ]
