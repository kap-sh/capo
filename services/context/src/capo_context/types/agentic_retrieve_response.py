"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.answer
    import capo_context.types.authorization_required
    import capo_context.types.citation_list
    import capo_context.types.retrieved_context_list


class AgenticRetrieveResponse(TypedDict, closed=True):
    retrieved_context: "capo_context.types.retrieved_context_list.RetrievedContextList"
    """The ranked, structured context that the agent assembled across all iterations, without duplicates. Always present. Each entry is a graph node, a graph edge, or a document."""
    answer: NotRequired["capo_context.types.answer.Answer"]
    """The synthesized natural-language answer, when one was generated."""
    citations: NotRequired["capo_context.types.citation_list.CitationList"]
    """Maps spans of answer to the supporting entities, when an answer was generated."""
    authorization_required: NotRequired[
        "capo_context.types.authorization_required.AuthorizationRequired"
    ]
    """Present when you must authorize access to a third-party resource. If `retrievedContext` is empty, no result was retrieved. Otherwise, the result leaves out one or more resources that you have not authorized. Show `authorizationUrl` to the user and retry after they consent."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveResponse) -> dict:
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
    if "authorization_required" in value:
        import capo_context.types.authorization_required

        out["authorizationRequired"] = (
            capo_context.types.authorization_required.serialize_cbor(
                value["authorization_required"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> AgenticRetrieveResponse:
    out: AgenticRetrieveResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("authorizationRequired") is not None:
        import capo_context.types.authorization_required

        out["authorization_required"] = (
            capo_context.types.authorization_required.deserialize_cbor(
                data["authorizationRequired"]
            )
        )
    return out


def redact_sensitive(value: AgenticRetrieveResponse) -> dict[str, Any]:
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
    if "authorization_required" in value:
        import capo_context.types.authorization_required

        out["authorization_required"] = (
            capo_context.types.authorization_required.redact_sensitive(
                value["authorization_required"]
            )
        )
    return out
