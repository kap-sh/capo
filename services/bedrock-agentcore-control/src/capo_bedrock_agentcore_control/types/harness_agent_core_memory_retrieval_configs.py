"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessAgentCoreMemoryRetrievalConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness_agent_core_memory_retrieval_config

HarnessAgentCoreMemoryRetrievalConfigs: TypeAlias = dict[
    "str",
    "capo_bedrock_agentcore_control.types.harness_agent_core_memory_retrieval_config.HarnessAgentCoreMemoryRetrievalConfig",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: HarnessAgentCoreMemoryRetrievalConfigs) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_bedrock_agentcore_control.types.harness_agent_core_memory_retrieval_config

        out[key] = (
            capo_bedrock_agentcore_control.types.harness_agent_core_memory_retrieval_config._serialize_json(
                value
            )
        )
    return out


def _deserialize_json(data: dict) -> HarnessAgentCoreMemoryRetrievalConfigs:
    out: HarnessAgentCoreMemoryRetrievalConfigs = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agentcore_control.types.harness_agent_core_memory_retrieval_config

        out[key] = (
            capo_bedrock_agentcore_control.types.harness_agent_core_memory_retrieval_config._deserialize_json(
                value
            )
        )
    return out
