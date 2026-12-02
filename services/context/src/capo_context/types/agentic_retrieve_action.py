"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveAction``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agentic_retrieve_source_retriever_list
    import capo_context.types.trace_message


class AgenticRetrieveAction(TypedDict, closed=True):
    input_query: NotRequired["capo_context.types.trace_message.TraceMessage"]
    """<p>The query the agent composed.</p>"""
    source_retrievers: NotRequired[
        "capo_context.types.agentic_retrieve_source_retriever_list.AgenticRetrieveSourceRetrieverList"
    ]
    """<p>The sources that the retrieval targets: an agent context, a knowledge base, or a data source.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveAction) -> dict:
    out: dict = {}
    if "input_query" in value:
        out["inputQuery"] = value["input_query"]
    if "source_retrievers" in value:
        import capo_context.types.agentic_retrieve_source_retriever_list

        out["sourceRetrievers"] = (
            capo_context.types.agentic_retrieve_source_retriever_list.serialize_cbor(
                value["source_retrievers"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> AgenticRetrieveAction:
    out: AgenticRetrieveAction = {}  # type: ignore[typeddict-item]
    if data.get("inputQuery") is not None:
        out["input_query"] = data["inputQuery"]
    if data.get("sourceRetrievers") is not None:
        import capo_context.types.agentic_retrieve_source_retriever_list

        out["source_retrievers"] = (
            capo_context.types.agentic_retrieve_source_retriever_list.deserialize_cbor(
                data["sourceRetrievers"]
            )
        )
    return out


def redact_sensitive(value: AgenticRetrieveAction) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "input_query" in value:
        out["input_query"] = "*** Sensitive Data Redacted ***"
    return out
