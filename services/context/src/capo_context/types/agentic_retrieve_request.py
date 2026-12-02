"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.analysis_configuration
    import capo_context.types.message_list
    import capo_context.types.retrieval_configuration
    import capo_context.types.session_id


class AgenticRetrieveRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """The agent context to retrieve from, by its ID or ARN."""
    messages: "capo_context.types.message_list.MessageList"
    """The conversation, as an ordered list of turns. A single-question caller sends one user message. The list carries multi-turn history so a follow-up resolves against earlier turns."""
    session_id: NotRequired["capo_context.types.session_id.SessionId"]
    """Optional. A key that you supply to group related calls, for example the turns of one conversation, for trace storage and analysis. Grouping is per account, across agent contexts, so use a value that is unique to each conversation."""
    analysis_configuration: NotRequired[
        "capo_context.types.analysis_configuration.AnalysisConfiguration"
    ]
    """Optional controls for post-call analysis of the retrieval: whether its trace is stored for analysis."""
    retrieval_configuration: NotRequired[
        "capo_context.types.retrieval_configuration.RetrievalConfiguration"
    ]
    """Optional bounds and configuration for the agent loop."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    import capo_context.types.message_list

    out["messages"] = capo_context.types.message_list.serialize_cbor(value["messages"])
    if "session_id" in value:
        out["sessionId"] = value["session_id"]
    if "analysis_configuration" in value:
        import capo_context.types.analysis_configuration

        out["analysisConfiguration"] = (
            capo_context.types.analysis_configuration.serialize_cbor(
                value["analysis_configuration"]
            )
        )
    if "retrieval_configuration" in value:
        import capo_context.types.retrieval_configuration

        out["retrievalConfiguration"] = (
            capo_context.types.retrieval_configuration.serialize_cbor(
                value["retrieval_configuration"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> AgenticRetrieveRequest:
    out: AgenticRetrieveRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("messages") is not None:
        import capo_context.types.message_list

        out["messages"] = capo_context.types.message_list.deserialize_cbor(
            data["messages"]
        )
    else:
        out["messages"] = []
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    if data.get("analysisConfiguration") is not None:
        import capo_context.types.analysis_configuration

        out["analysis_configuration"] = (
            capo_context.types.analysis_configuration.deserialize_cbor(
                data["analysisConfiguration"]
            )
        )
    if data.get("retrievalConfiguration") is not None:
        import capo_context.types.retrieval_configuration

        out["retrieval_configuration"] = (
            capo_context.types.retrieval_configuration.deserialize_cbor(
                data["retrievalConfiguration"]
            )
        )
    return out


def redact_sensitive(value: AgenticRetrieveRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "messages" in value:
        import capo_context.types.message_list

        out["messages"] = capo_context.types.message_list.redact_sensitive(
            value["messages"]
        )
    return out
