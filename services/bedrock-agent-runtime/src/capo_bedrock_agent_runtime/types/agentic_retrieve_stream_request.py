"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveStreamRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.agentic_retrieve_configuration
    import capo_bedrock_agent_runtime.types.agentic_retrieve_instruction_configuration
    import capo_bedrock_agent_runtime.types.agentic_retrieve_memory_configuration
    import capo_bedrock_agent_runtime.types.agentic_retrieve_messages
    import capo_bedrock_agent_runtime.types.agentic_retrieve_policy_configuration
    import capo_bedrock_agent_runtime.types.agentic_retrievers
    import capo_bedrock_agent_runtime.types.next_token
    import capo_bedrock_agent_runtime.types.user_context


class AgenticRetrieveStreamRequest(TypedDict, closed=True):
    messages: "capo_bedrock_agent_runtime.types.agentic_retrieve_messages.AgenticRetrieveMessages"
    """<p>The list of messages for the agentic retrieval conversation.</p>"""
    retrievers: "capo_bedrock_agent_runtime.types.agentic_retrievers.AgenticRetrievers"
    """<p>The list of retrievers to use for agentic retrieval.</p>"""
    agentic_retrieve_configuration: "capo_bedrock_agent_runtime.types.agentic_retrieve_configuration.AgenticRetrieveConfiguration"
    """<p>Configuration settings for the agentic retrieval operation.</p>"""
    policy_configuration: NotRequired[
        "capo_bedrock_agent_runtime.types.agentic_retrieve_policy_configuration.AgenticRetrievePolicyConfiguration"
    ]
    """<p>Policy configuration for guardrails and content filtering.</p>"""
    next_token: NotRequired["capo_bedrock_agent_runtime.types.next_token.NextToken"]
    """<p>Opaque continuation token for paginated results.</p>"""
    user_context: NotRequired[
        "capo_bedrock_agent_runtime.types.user_context.UserContext"
    ]
    """<p>Contains information about the user making the request. This is used for access control filtering to ensure that retrieval results only include documents the user is authorized to access.</p>"""
    memory_configuration: NotRequired[
        "capo_bedrock_agent_runtime.types.agentic_retrieve_memory_configuration.AgenticRetrieveMemoryConfiguration"
    ]
    """<p>The configuration for using an Amazon Bedrock AgentCore Memory resource with this retrieval.</p>"""
    retrieval_instruction_configuration: NotRequired[
        "capo_bedrock_agent_runtime.types.agentic_retrieve_instruction_configuration.AgenticRetrieveInstructionConfiguration"
    ]
    """<p>A retrieval instruction to apply to this request.</p>"""
    generate_response: NotRequired["bool"]
    """<p>Whether to generate a response based on the retrieved results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgenticRetrieveStreamRequest) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.agentic_retrieve_messages

    out["messages"] = (
        capo_bedrock_agent_runtime.types.agentic_retrieve_messages._serialize_json(
            value["messages"]
        )
    )
    import capo_bedrock_agent_runtime.types.agentic_retrievers

    out["retrievers"] = (
        capo_bedrock_agent_runtime.types.agentic_retrievers._serialize_json(
            value["retrievers"]
        )
    )
    import capo_bedrock_agent_runtime.types.agentic_retrieve_configuration

    out["agenticRetrieveConfiguration"] = (
        capo_bedrock_agent_runtime.types.agentic_retrieve_configuration._serialize_json(
            value["agentic_retrieve_configuration"]
        )
    )
    if "policy_configuration" in value:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_policy_configuration

        out["policyConfiguration"] = (
            capo_bedrock_agent_runtime.types.agentic_retrieve_policy_configuration._serialize_json(
                value["policy_configuration"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "user_context" in value:
        import capo_bedrock_agent_runtime.types.user_context

        out["userContext"] = (
            capo_bedrock_agent_runtime.types.user_context._serialize_json(
                value["user_context"]
            )
        )
    if "memory_configuration" in value:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_memory_configuration

        out["memoryConfiguration"] = (
            capo_bedrock_agent_runtime.types.agentic_retrieve_memory_configuration._serialize_json(
                value["memory_configuration"]
            )
        )
    if "retrieval_instruction_configuration" in value:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_instruction_configuration

        out["retrievalInstructionConfiguration"] = (
            capo_bedrock_agent_runtime.types.agentic_retrieve_instruction_configuration._serialize_json(
                value["retrieval_instruction_configuration"]
            )
        )
    if "generate_response" in value:
        out["generateResponse"] = value["generate_response"]
    return out


def _redact_sensitive(value: AgenticRetrieveStreamRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "messages" in value:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_messages

        out["messages"] = (
            capo_bedrock_agent_runtime.types.agentic_retrieve_messages._redact_sensitive(
                value["messages"]
            )
        )
    if "retrievers" in value:
        import capo_bedrock_agent_runtime.types.agentic_retrievers

        out["retrievers"] = (
            capo_bedrock_agent_runtime.types.agentic_retrievers._redact_sensitive(
                value["retrievers"]
            )
        )
    if "user_context" in value:
        out["user_context"] = "*** Sensitive Data Redacted ***"
    return out
