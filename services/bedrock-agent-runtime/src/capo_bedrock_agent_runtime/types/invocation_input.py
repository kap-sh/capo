"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InvocationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.action_group_invocation_input
    import capo_bedrock_agent_runtime.types.agent_collaborator_invocation_input
    import capo_bedrock_agent_runtime.types.code_interpreter_invocation_input
    import capo_bedrock_agent_runtime.types.invocation_type
    import capo_bedrock_agent_runtime.types.knowledge_base_lookup_input
    import capo_bedrock_agent_runtime.types.trace_id


class InvocationInput(TypedDict, closed=True):
    trace_id: NotRequired["capo_bedrock_agent_runtime.types.trace_id.TraceId"]
    """<p>The unique identifier of the trace.</p>"""
    invocation_type: NotRequired[
        "capo_bedrock_agent_runtime.types.invocation_type.InvocationType"
    ]
    """<p>Specifies whether the agent is invoking an action group or a knowledge base.</p>"""
    action_group_invocation_input: NotRequired[
        "capo_bedrock_agent_runtime.types.action_group_invocation_input.ActionGroupInvocationInput"
    ]
    """<p>Contains information about the action group to be invoked.</p>"""
    knowledge_base_lookup_input: NotRequired[
        "capo_bedrock_agent_runtime.types.knowledge_base_lookup_input.KnowledgeBaseLookupInput"
    ]
    """<p>Contains details about the knowledge base to look up and the query to be made.</p>"""
    code_interpreter_invocation_input: NotRequired[
        "capo_bedrock_agent_runtime.types.code_interpreter_invocation_input.CodeInterpreterInvocationInput"
    ]
    """<p>Contains information about the code interpreter to be invoked.</p>"""
    agent_collaborator_invocation_input: NotRequired[
        "capo_bedrock_agent_runtime.types.agent_collaborator_invocation_input.AgentCollaboratorInvocationInput"
    ]
    """<p>The collaborator's invocation input.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvocationInput:
    out: InvocationInput = {}  # type: ignore[typeddict-item]
    if data.get("traceId") is not None:
        out["trace_id"] = data["traceId"]
    if data.get("invocationType") is not None:
        import capo_bedrock_agent_runtime.types.invocation_type

        out["invocation_type"] = (
            capo_bedrock_agent_runtime.types.invocation_type._deserialize_json(
                data["invocationType"]
            )
        )
    if data.get("actionGroupInvocationInput") is not None:
        import capo_bedrock_agent_runtime.types.action_group_invocation_input

        out["action_group_invocation_input"] = (
            capo_bedrock_agent_runtime.types.action_group_invocation_input._deserialize_json(
                data["actionGroupInvocationInput"]
            )
        )
    if data.get("knowledgeBaseLookupInput") is not None:
        import capo_bedrock_agent_runtime.types.knowledge_base_lookup_input

        out["knowledge_base_lookup_input"] = (
            capo_bedrock_agent_runtime.types.knowledge_base_lookup_input._deserialize_json(
                data["knowledgeBaseLookupInput"]
            )
        )
    if data.get("codeInterpreterInvocationInput") is not None:
        import capo_bedrock_agent_runtime.types.code_interpreter_invocation_input

        out["code_interpreter_invocation_input"] = (
            capo_bedrock_agent_runtime.types.code_interpreter_invocation_input._deserialize_json(
                data["codeInterpreterInvocationInput"]
            )
        )
    if data.get("agentCollaboratorInvocationInput") is not None:
        import capo_bedrock_agent_runtime.types.agent_collaborator_invocation_input

        out["agent_collaborator_invocation_input"] = (
            capo_bedrock_agent_runtime.types.agent_collaborator_invocation_input._deserialize_json(
                data["agentCollaboratorInvocationInput"]
            )
        )
    return out
