"""Generated from Smithy shape ``com.amazonaws.context#SearchAgentContextResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.search_agent_context_result_entity

SearchAgentContextResultList: TypeAlias = list[
    "capo_context.types.search_agent_context_result_entity.SearchAgentContextResultEntity"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SearchAgentContextResultList) -> list:
    import capo_context.types.search_agent_context_result_entity

    out: list = []
    for item in value:
        out.append(
            capo_context.types.search_agent_context_result_entity.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> SearchAgentContextResultList:
    import capo_context.types.search_agent_context_result_entity

    out: SearchAgentContextResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_context.types.search_agent_context_result_entity.deserialize_cbor(item)
        )
    return out


def redact_sensitive(value: SearchAgentContextResultList) -> list[Any]:
    import capo_context.types.search_agent_context_result_entity

    return [
        capo_context.types.search_agent_context_result_entity.redact_sensitive(item)
        for item in value
    ]
