"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveStreamRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.analysis_configuration
    import capo_context.types.message_list
    import capo_context.types.session_id
    import capo_context.types.stream_retrieval_configuration


class AgenticRetrieveStreamRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context to retrieve from, by its ID or ARN.</p>"""
    messages: "capo_context.types.message_list.MessageList"
    """<p>The conversation, as an ordered list of turns. A single-question caller sends one user message. The list carries multi-turn history so a follow-up resolves against earlier turns.</p>"""
    session_id: NotRequired["capo_context.types.session_id.SessionId"]
    """<p>Optional. A key that you supply to group related calls, for example the turns of one conversation, for trace storage and analysis. Grouping is per account, across agent contexts, so use a value that is unique to each conversation.</p>"""
    analysis_configuration: NotRequired[
        "capo_context.types.analysis_configuration.AnalysisConfiguration"
    ]
    """<p>Optional controls for post-call analysis of the retrieval: whether its trace is stored for analysis. Trace events are streamed either way.</p>"""
    retrieval_configuration: NotRequired[
        "capo_context.types.stream_retrieval_configuration.StreamRetrievalConfiguration"
    ]
    """<p>Optional bounds and configuration for the agent loop.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgenticRetrieveStreamRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    import capo_context.types.message_list

    out["messages"] = capo_context.types.message_list._serialize_cbor(value["messages"])
    if "session_id" in value:
        out["sessionId"] = value["session_id"]
    if "analysis_configuration" in value:
        import capo_context.types.analysis_configuration

        out["analysisConfiguration"] = (
            capo_context.types.analysis_configuration._serialize_cbor(
                value["analysis_configuration"]
            )
        )
    if "retrieval_configuration" in value:
        import capo_context.types.stream_retrieval_configuration

        out["retrievalConfiguration"] = (
            capo_context.types.stream_retrieval_configuration._serialize_cbor(
                value["retrieval_configuration"]
            )
        )
    return out


def _redact_sensitive(value: AgenticRetrieveStreamRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "messages" in value:
        import capo_context.types.message_list

        out["messages"] = capo_context.types.message_list._redact_sensitive(
            value["messages"]
        )
    return out
