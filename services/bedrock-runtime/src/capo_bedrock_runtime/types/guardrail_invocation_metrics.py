"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailInvocationMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_coverage
    import capo_bedrock_runtime.types.guardrail_processing_latency
    import capo_bedrock_runtime.types.guardrail_usage


class GuardrailInvocationMetrics(TypedDict, closed=True):
    guardrail_processing_latency: NotRequired[
        "capo_bedrock_runtime.types.guardrail_processing_latency.GuardrailProcessingLatency"
    ]
    """<p>The processing latency details for the guardrail invocation metrics.</p>"""
    usage: NotRequired["capo_bedrock_runtime.types.guardrail_usage.GuardrailUsage"]
    """<p>The usage details for the guardrail invocation metrics.</p>"""
    guardrail_coverage: NotRequired[
        "capo_bedrock_runtime.types.guardrail_coverage.GuardrailCoverage"
    ]
    """<p>The coverage details for the guardrail invocation metrics.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailInvocationMetrics:
    out: GuardrailInvocationMetrics = {}  # type: ignore[typeddict-item]
    if data.get("guardrailProcessingLatency") is not None:
        out["guardrail_processing_latency"] = data["guardrailProcessingLatency"]
    if data.get("usage") is not None:
        import capo_bedrock_runtime.types.guardrail_usage

        out["usage"] = capo_bedrock_runtime.types.guardrail_usage._deserialize_json(
            data["usage"]
        )
    if data.get("guardrailCoverage") is not None:
        import capo_bedrock_runtime.types.guardrail_coverage

        out["guardrail_coverage"] = (
            capo_bedrock_runtime.types.guardrail_coverage._deserialize_json(
                data["guardrailCoverage"]
            )
        )
    return out
