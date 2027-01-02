"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveSourceRetrieverList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.agentic_retrieve_source_retriever

AgenticRetrieveSourceRetrieverList: TypeAlias = list[
    "capo_context.types.agentic_retrieve_source_retriever.AgenticRetrieveSourceRetriever"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgenticRetrieveSourceRetrieverList:
    import capo_context.types.agentic_retrieve_source_retriever

    out: AgenticRetrieveSourceRetrieverList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_context.types.agentic_retrieve_source_retriever._deserialize_cbor(item)
        )
    return out
