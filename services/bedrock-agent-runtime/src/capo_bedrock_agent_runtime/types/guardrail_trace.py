"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailTrace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_action
    import capo_bedrock_agent_runtime.types.guardrail_assessment_list
    import capo_bedrock_agent_runtime.types.metadata
    import capo_bedrock_agent_runtime.types.trace_id


class GuardrailTrace(TypedDict, closed=True):
    action: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_action.GuardrailAction"
    ]
    """<p>The trace action details used with the Guardrail.</p>"""
    trace_id: NotRequired["capo_bedrock_agent_runtime.types.trace_id.TraceId"]
    """<p>The details of the trace Id used in the Guardrail Trace.</p>"""
    input_assessments: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_assessment_list.GuardrailAssessmentList"
    ]
    """<p>The details of the input assessments used in the Guardrail Trace.</p>"""
    output_assessments: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_assessment_list.GuardrailAssessmentList"
    ]
    """<p>The details of the output assessments used in the Guardrail Trace.</p>"""
    metadata: NotRequired["capo_bedrock_agent_runtime.types.metadata.Metadata"]
    """<p>Contains information about the Guardrail output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailTrace:
    out: GuardrailTrace = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_action

        out["action"] = (
            capo_bedrock_agent_runtime.types.guardrail_action._deserialize_json(
                data["action"]
            )
        )
    if data.get("traceId") is not None:
        out["trace_id"] = data["traceId"]
    if data.get("inputAssessments") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_assessment_list

        out["input_assessments"] = (
            capo_bedrock_agent_runtime.types.guardrail_assessment_list._deserialize_json(
                data["inputAssessments"]
            )
        )
    if data.get("outputAssessments") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_assessment_list

        out["output_assessments"] = (
            capo_bedrock_agent_runtime.types.guardrail_assessment_list._deserialize_json(
                data["outputAssessments"]
            )
        )
    if data.get("metadata") is not None:
        import capo_bedrock_agent_runtime.types.metadata

        out["metadata"] = capo_bedrock_agent_runtime.types.metadata._deserialize_json(
            data["metadata"]
        )
    return out
