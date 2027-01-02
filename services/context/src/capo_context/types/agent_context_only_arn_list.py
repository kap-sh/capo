"""Generated from Smithy shape ``com.amazonaws.context#AgentContextOnlyArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.agent_context_arn_string

AgentContextOnlyArnList: TypeAlias = list[
    "capo_context.types.agent_context_arn_string.AgentContextArnString"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentContextOnlyArnList) -> list:
    return list(value)
