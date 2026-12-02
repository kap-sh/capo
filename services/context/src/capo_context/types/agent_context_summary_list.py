"""Generated from Smithy shape ``com.amazonaws.context#AgentContextSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.agent_context_summary

AgentContextSummaryList: TypeAlias = list[
    "capo_context.types.agent_context_summary.AgentContextSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentContextSummaryList) -> list:
    import capo_context.types.agent_context_summary

    out: list = []
    for item in value:
        out.append(capo_context.types.agent_context_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AgentContextSummaryList:
    import capo_context.types.agent_context_summary

    out: AgentContextSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.agent_context_summary.deserialize_cbor(item))
    return out
