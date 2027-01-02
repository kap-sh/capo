"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#StrategySelector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchmemory.types.memory_type
    import capo_opensearchmemory.types.strategy_name_list


class StrategySelector(TypedDict, closed=True):
    memory_type: "capo_opensearchmemory.types.memory_type.MemoryType"
    """<p>The memory type to search or list.</p>"""
    memory_strategy_names: NotRequired[
        "capo_opensearchmemory.types.strategy_name_list.StrategyNameList"
    ]
    """<p>Specific strategy names of <code>memoryType</code>. Omit it to include every strategy of that type.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StrategySelector) -> dict:
    out: dict = {}
    import capo_opensearchmemory.types.memory_type

    out["memoryType"] = capo_opensearchmemory.types.memory_type._serialize_aws_json_1_0(
        value["memory_type"]
    )
    if "memory_strategy_names" in value:
        import capo_opensearchmemory.types.strategy_name_list

        out["memoryStrategyNames"] = (
            capo_opensearchmemory.types.strategy_name_list._serialize_aws_json_1_0(
                value["memory_strategy_names"]
            )
        )
    return out
