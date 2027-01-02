"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#MemoryStrategyList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchmemory.types.memory_strategy

MemoryStrategyList: TypeAlias = list[
    "capo_opensearchmemory.types.memory_strategy.MemoryStrategy"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MemoryStrategyList) -> list:
    import capo_opensearchmemory.types.memory_strategy

    out: list = []
    for item in value:
        out.append(
            capo_opensearchmemory.types.memory_strategy._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> MemoryStrategyList:
    import capo_opensearchmemory.types.memory_strategy

    out: MemoryStrategyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchmemory.types.memory_strategy._deserialize_aws_json_1_0(item)
        )
    return out


def _redact_sensitive(value: MemoryStrategyList) -> list[Any]:
    import capo_opensearchmemory.types.memory_strategy

    return [
        capo_opensearchmemory.types.memory_strategy._redact_sensitive(item)
        for item in value
    ]
