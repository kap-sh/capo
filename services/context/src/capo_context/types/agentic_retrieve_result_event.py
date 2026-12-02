"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveResultEvent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.answer
    import capo_context.types.citation_list
    import capo_context.types.retrieved_context_list


class AgenticRetrieveResultEvent(TypedDict, closed=True):
    retrieved_context: "capo_context.types.retrieved_context_list.RetrievedContextList"
    """<p>The ranked, structured context that the agent assembled across all iterations, without duplicates. Always present. Each entry is a graph node, a graph edge, or a document.</p>"""
    answer: NotRequired["capo_context.types.answer.Answer"]
    """<p>The synthesized natural-language answer, when one was generated.</p>"""
    citations: NotRequired["capo_context.types.citation_list.CitationList"]
    """<p>Maps spans of answer to the supporting entities, when an answer was generated.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveResultEvent) -> dict:
    out: dict = {}
    import capo_context.types.retrieved_context_list

    out["retrievedContext"] = capo_context.types.retrieved_context_list.serialize_cbor(
        value["retrieved_context"]
    )
    if "answer" in value:
        out["answer"] = value["answer"]
    if "citations" in value:
        import capo_context.types.citation_list

        out["citations"] = capo_context.types.citation_list.serialize_cbor(
            value["citations"]
        )
    return out


def deserialize_cbor(data: dict) -> AgenticRetrieveResultEvent:
    out: AgenticRetrieveResultEvent = {}  # type: ignore[typeddict-item]
    if data.get("retrievedContext") is not None:
        import capo_context.types.retrieved_context_list

        out["retrieved_context"] = (
            capo_context.types.retrieved_context_list.deserialize_cbor(
                data["retrievedContext"]
            )
        )
    else:
        out["retrieved_context"] = []
    if data.get("answer") is not None:
        out["answer"] = data["answer"]
    if data.get("citations") is not None:
        import capo_context.types.citation_list

        out["citations"] = capo_context.types.citation_list.deserialize_cbor(
            data["citations"]
        )
    return out


def redact_sensitive(value: AgenticRetrieveResultEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "retrieved_context" in value:
        import capo_context.types.retrieved_context_list

        out["retrieved_context"] = (
            capo_context.types.retrieved_context_list.redact_sensitive(
                value["retrieved_context"]
            )
        )
    if "answer" in value:
        out["answer"] = "*** Sensitive Data Redacted ***"
    return out
