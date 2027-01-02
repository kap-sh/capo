"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#NodeInputExecutionChain``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.node_input_execution_chain_item

NodeInputExecutionChain: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.node_input_execution_chain_item.NodeInputExecutionChainItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NodeInputExecutionChain:
    import capo_bedrock_agent_runtime.types.node_input_execution_chain_item

    out: NodeInputExecutionChain = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.node_input_execution_chain_item._deserialize_json(
                item
            )
        )
    return out
