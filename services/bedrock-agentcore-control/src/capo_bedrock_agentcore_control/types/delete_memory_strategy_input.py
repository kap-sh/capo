"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#DeleteMemoryStrategyInput``."""

from typing_extensions import TypedDict


class DeleteMemoryStrategyInput(TypedDict, closed=True):
    memory_strategy_id: "str"
    """<p>The unique identifier of the memory strategy to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteMemoryStrategyInput) -> dict:
    out: dict = {}
    out["memoryStrategyId"] = value["memory_strategy_id"]
    return out
