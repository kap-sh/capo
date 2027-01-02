"""Generated from Smithy shape ``com.amazonaws.context#TraceAnalysisConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.context_agent_traces_status
    import capo_context.types.role_arn
    import capo_context.types.trace_analysis_status


class TraceAnalysisConfig(TypedDict, closed=True):
    status: NotRequired["capo_context.types.trace_analysis_status.TraceAnalysisStatus"]
    """<p>Specifies whether you allow AWS Context to use <code>traceAnalysisRole</code> to analyze this agent context's agent traces, and to capture its own agents' traces as <code>includeContextAgentTraces</code> specifies. Defaults to <code>ENABLED</code> when you set <code>traceAnalysisConfig</code> on CreateAgentContext. Setting it to <code>ENABLED</code> requires <code>traceAnalysisRole</code>. Setting it to <code>DISABLED</code> removes the role. An agent context that has never set it reads <code>ENABLED</code> when it has a <code>traceAnalysisRole</code>, and <code>DISABLED</code> otherwise.</p>"""
    trace_analysis_role: NotRequired["capo_context.types.role_arn.RoleArn"]
    """<p>The IAM role that AWS Context assumes to access the agent context's connected source data when it analyzes agent traces. The role must be in the same account as the agent context. Its trust policy must allow the AWS Context service principal, with <code>aws:SourceArn</code> set to the agent context's ARN and <code>aws:SourceAccount</code> set to its account. You must have <code>iam:PassRole</code> permission on the role to pass it to AWS Context. Otherwise, the request fails with <code>AccessDeniedException</code>. Required to set <code>status</code> to <code>ENABLED</code>. You can't set it while <code>status</code> is <code>DISABLED</code>.</p>"""
    include_context_agent_traces: NotRequired[
        "capo_context.types.context_agent_traces_status.ContextAgentTracesStatus"
    ]
    """<p>Specifies whether trace analysis includes traces from the agents built into AWS Context, such as the retrieval agent. Uses <code>traceAnalysisRole</code> and takes effect only while <code>status</code> is <code>ENABLED</code>. An agent context that has never set it reads <code>ENABLED</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TraceAnalysisConfig) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_context.types.trace_analysis_status

        out["status"] = capo_context.types.trace_analysis_status._serialize_cbor(
            value["status"]
        )
    if "trace_analysis_role" in value:
        out["traceAnalysisRole"] = value["trace_analysis_role"]
    if "include_context_agent_traces" in value:
        import capo_context.types.context_agent_traces_status

        out["includeContextAgentTraces"] = (
            capo_context.types.context_agent_traces_status._serialize_cbor(
                value["include_context_agent_traces"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> TraceAnalysisConfig:
    out: TraceAnalysisConfig = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_context.types.trace_analysis_status

        out["status"] = capo_context.types.trace_analysis_status._deserialize_cbor(
            data["status"]
        )
    if data.get("traceAnalysisRole") is not None:
        out["trace_analysis_role"] = data["traceAnalysisRole"]
    if data.get("includeContextAgentTraces") is not None:
        import capo_context.types.context_agent_traces_status

        out["include_context_agent_traces"] = (
            capo_context.types.context_agent_traces_status._deserialize_cbor(
                data["includeContextAgentTraces"]
            )
        )
    return out
