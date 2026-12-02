"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveSourceRetrieverList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.agentic_retrieve_source_retriever

AgenticRetrieveSourceRetrieverList: TypeAlias = list[
    "capo_context.types.agentic_retrieve_source_retriever.AgenticRetrieveSourceRetriever"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveSourceRetrieverList) -> list:
    import capo_context.types.agentic_retrieve_source_retriever

    out: list = []
    for item in value:
        out.append(
            capo_context.types.agentic_retrieve_source_retriever.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> AgenticRetrieveSourceRetrieverList:
    import capo_context.types.agentic_retrieve_source_retriever

    out: AgenticRetrieveSourceRetrieverList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_context.types.agentic_retrieve_source_retriever.deserialize_cbor(item)
        )
    return out
