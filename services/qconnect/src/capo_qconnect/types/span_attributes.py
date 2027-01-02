"""Generated from Smithy shape ``com.amazonaws.qconnect#SpanAttributes``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.ai_agent_type
    import capo_qconnect.types.ai_prompt_type
    import capo_qconnect.types.arn_with_qualifier
    import capo_qconnect.types.generic_arn
    import capo_qconnect.types.interaction_mode
    import capo_qconnect.types.name
    import capo_qconnect.types.non_empty_string
    import capo_qconnect.types.return_reason
    import capo_qconnect.types.span_finish_reason_list
    import capo_qconnect.types.span_guardrail_assessment_list
    import capo_qconnect.types.span_message_list
    import capo_qconnect.types.span_message_value_list
    import capo_qconnect.types.uuid


class SpanAttributes(TypedDict, closed=True):
    operation_name: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>Action being performed</p>"""
    provider_name: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>Model provider identifier (e.g., aws.bedrock)</p>"""
    error_type: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>Error classification if span failed (e.g., throttle, timeout)</p>"""
    agent_id: NotRequired["capo_qconnect.types.uuid.Uuid"]
    """<p>Amazon Connect agent ID</p>"""
    instance_arn: NotRequired["capo_qconnect.types.generic_arn.GenericArn"]
    """<p>Amazon Connect instance ARN</p>"""
    contact_id: NotRequired["capo_qconnect.types.uuid.Uuid"]
    """<p>Amazon Connect contact identifier</p>"""
    initial_contact_id: NotRequired["capo_qconnect.types.uuid.Uuid"]
    """<p>Amazon Connect contact identifier</p>"""
    session_name: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>Session name</p>"""
    ai_agent_arn: NotRequired["capo_qconnect.types.arn_with_qualifier.ArnWithQualifier"]
    """<p>AI agent ARN</p>"""
    ai_agent_type: NotRequired["capo_qconnect.types.ai_agent_type.AIAgentType"]
    """<p>AI agent type</p>"""
    ai_agent_name: NotRequired["capo_qconnect.types.name.Name"]
    """<p>AI agent name</p>"""
    ai_agent_id: NotRequired["capo_qconnect.types.uuid.Uuid"]
    """<p>AI agent identifier</p>"""
    ai_agent_version: NotRequired["int"]
    """<p>AI agent version number</p>"""
    ai_agent_invoker: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>Entity that invoked the AI agent</p>"""
    ai_agent_orchestrator_use_case: NotRequired[
        "capo_qconnect.types.non_empty_string.NonEmptyString"
    ]
    """<p>AI agent orchestrator use case</p>"""
    interaction_mode: NotRequired[
        "capo_qconnect.types.interaction_mode.InteractionMode"
    ]
    """<p>How the orchestrator engaged the collaborator agent. Present on spans that invoke a collaborator agent.</p>"""
    target_agent_id: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>Identifier of the collaborator agent being invoked. For first-party collaborators this is the Amazon Connect AI agent ID; for third-party collaborators this is the external application ID.</p>"""
    return_reason: NotRequired["capo_qconnect.types.return_reason.ReturnReason"]
    """<p>Reason a sub-agent returned control to the calling agent. Present on return_to_agent spans.</p>"""
    request_model: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>LLM model ID for request (e.g., anthropic.claude-3-sonnet)</p>"""
    request_max_tokens: NotRequired["int"]
    """<p>Maximum tokens configured for generation</p>"""
    temperature: NotRequired["float"]
    """<p>Sampling temperature for generation</p>"""
    top_p: NotRequired["float"]
    """<p>Top-p sampling parameter for generation</p>"""
    response_model: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>Actual model used for response (usually matches requestModel)</p>"""
    response_finish_reasons: NotRequired[
        "capo_qconnect.types.span_finish_reason_list.SpanFinishReasonList"
    ]
    """<p>Generation termination reasons (e.g., stop, max_tokens)</p>"""
    usage_input_tokens: NotRequired["int"]
    """<p>Number of input tokens in prompt</p>"""
    usage_output_tokens: NotRequired["int"]
    """<p>Number of output tokens in response</p>"""
    usage_total_tokens: NotRequired["int"]
    """<p>Total tokens consumed (input + output)</p>"""
    cache_read_input_tokens: NotRequired["int"]
    """<p>Number of input tokens that were retrieved from cache</p>"""
    cache_write_input_tokens: NotRequired["int"]
    """<p>Number of input tokens that were written to cache in this request</p>"""
    input_messages: NotRequired["capo_qconnect.types.span_message_list.SpanMessageList"]
    """<p>Input message collection sent to LLM</p>"""
    output_messages: NotRequired[
        "capo_qconnect.types.span_message_list.SpanMessageList"
    ]
    """<p>Output message collection received from LLM</p>"""
    system_instructions: NotRequired[
        "capo_qconnect.types.span_message_value_list.SpanMessageValueList"
    ]
    """<p>System prompt instructions</p>"""
    prompt_arn: NotRequired["capo_qconnect.types.arn_with_qualifier.ArnWithQualifier"]
    """<p>AI prompt ARN</p>"""
    prompt_id: NotRequired["capo_qconnect.types.uuid.Uuid"]
    """<p>AI prompt identifier</p>"""
    prompt_type: NotRequired["capo_qconnect.types.ai_prompt_type.AIPromptType"]
    """<p>AI prompt type</p>"""
    prompt_name: NotRequired["capo_qconnect.types.name.Name"]
    """<p>AI prompt name</p>"""
    prompt_version: NotRequired["int"]
    """<p>AI prompt version number</p>"""
    time_to_first_token_ms: NotRequired["int"]
    """<p>Time to first token in milliseconds, measured from when Amazon Bedrock was invoked to when the first token was returned</p>"""
    guardrail_assessments: NotRequired[
        "capo_qconnect.types.span_guardrail_assessment_list.SpanGuardrailAssessmentList"
    ]
    """<p>Guardrail assessments for the inference span. Absent on other span types and when no AI Guardrail is attached to the AI Agent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SpanAttributes:
    out: SpanAttributes = {}  # type: ignore[typeddict-item]
    if data.get("operationName") is not None:
        out["operation_name"] = data["operationName"]
    if data.get("providerName") is not None:
        out["provider_name"] = data["providerName"]
    if data.get("errorType") is not None:
        out["error_type"] = data["errorType"]
    if data.get("agentId") is not None:
        out["agent_id"] = data["agentId"]
    if data.get("instanceArn") is not None:
        out["instance_arn"] = data["instanceArn"]
    if data.get("contactId") is not None:
        out["contact_id"] = data["contactId"]
    if data.get("initialContactId") is not None:
        out["initial_contact_id"] = data["initialContactId"]
    if data.get("sessionName") is not None:
        out["session_name"] = data["sessionName"]
    if data.get("aiAgentArn") is not None:
        out["ai_agent_arn"] = data["aiAgentArn"]
    if data.get("aiAgentType") is not None:
        out["ai_agent_type"] = data["aiAgentType"]
    if data.get("aiAgentName") is not None:
        out["ai_agent_name"] = data["aiAgentName"]
    if data.get("aiAgentId") is not None:
        out["ai_agent_id"] = data["aiAgentId"]
    if data.get("aiAgentVersion") is not None:
        out["ai_agent_version"] = data["aiAgentVersion"]
    if data.get("aiAgentInvoker") is not None:
        out["ai_agent_invoker"] = data["aiAgentInvoker"]
    if data.get("aiAgentOrchestratorUseCase") is not None:
        out["ai_agent_orchestrator_use_case"] = data["aiAgentOrchestratorUseCase"]
    if data.get("interactionMode") is not None:
        out["interaction_mode"] = data["interactionMode"]
    if data.get("targetAgentId") is not None:
        out["target_agent_id"] = data["targetAgentId"]
    if data.get("returnReason") is not None:
        out["return_reason"] = data["returnReason"]
    if data.get("requestModel") is not None:
        out["request_model"] = data["requestModel"]
    if data.get("requestMaxTokens") is not None:
        out["request_max_tokens"] = data["requestMaxTokens"]
    if data.get("temperature") is not None:
        out["temperature"] = float(data["temperature"])
    if data.get("topP") is not None:
        out["top_p"] = float(data["topP"])
    if data.get("responseModel") is not None:
        out["response_model"] = data["responseModel"]
    if data.get("responseFinishReasons") is not None:
        import capo_qconnect.types.span_finish_reason_list

        out["response_finish_reasons"] = (
            capo_qconnect.types.span_finish_reason_list._deserialize_json(
                data["responseFinishReasons"]
            )
        )
    if data.get("usageInputTokens") is not None:
        out["usage_input_tokens"] = data["usageInputTokens"]
    if data.get("usageOutputTokens") is not None:
        out["usage_output_tokens"] = data["usageOutputTokens"]
    if data.get("usageTotalTokens") is not None:
        out["usage_total_tokens"] = data["usageTotalTokens"]
    if data.get("cacheReadInputTokens") is not None:
        out["cache_read_input_tokens"] = data["cacheReadInputTokens"]
    if data.get("cacheWriteInputTokens") is not None:
        out["cache_write_input_tokens"] = data["cacheWriteInputTokens"]
    if data.get("inputMessages") is not None:
        import capo_qconnect.types.span_message_list

        out["input_messages"] = capo_qconnect.types.span_message_list._deserialize_json(
            data["inputMessages"]
        )
    if data.get("outputMessages") is not None:
        import capo_qconnect.types.span_message_list

        out["output_messages"] = (
            capo_qconnect.types.span_message_list._deserialize_json(
                data["outputMessages"]
            )
        )
    if data.get("systemInstructions") is not None:
        import capo_qconnect.types.span_message_value_list

        out["system_instructions"] = (
            capo_qconnect.types.span_message_value_list._deserialize_json(
                data["systemInstructions"]
            )
        )
    if data.get("promptArn") is not None:
        out["prompt_arn"] = data["promptArn"]
    if data.get("promptId") is not None:
        out["prompt_id"] = data["promptId"]
    if data.get("promptType") is not None:
        out["prompt_type"] = data["promptType"]
    if data.get("promptName") is not None:
        out["prompt_name"] = data["promptName"]
    if data.get("promptVersion") is not None:
        out["prompt_version"] = data["promptVersion"]
    if data.get("timeToFirstTokenMs") is not None:
        out["time_to_first_token_ms"] = data["timeToFirstTokenMs"]
    if data.get("guardrailAssessments") is not None:
        import capo_qconnect.types.span_guardrail_assessment_list

        out["guardrail_assessments"] = (
            capo_qconnect.types.span_guardrail_assessment_list._deserialize_json(
                data["guardrailAssessments"]
            )
        )
    return out


def _redact_sensitive(value: SpanAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "input_messages" in value:
        import capo_qconnect.types.span_message_list

        out["input_messages"] = capo_qconnect.types.span_message_list._redact_sensitive(
            value["input_messages"]
        )
    if "output_messages" in value:
        import capo_qconnect.types.span_message_list

        out["output_messages"] = (
            capo_qconnect.types.span_message_list._redact_sensitive(
                value["output_messages"]
            )
        )
    if "system_instructions" in value:
        import capo_qconnect.types.span_message_value_list

        out["system_instructions"] = (
            capo_qconnect.types.span_message_value_list._redact_sensitive(
                value["system_instructions"]
            )
        )
    return out
