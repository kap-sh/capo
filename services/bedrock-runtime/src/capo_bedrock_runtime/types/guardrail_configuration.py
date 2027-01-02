"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_identifier
    import capo_bedrock_runtime.types.guardrail_trace
    import capo_bedrock_runtime.types.guardrail_version


class GuardrailConfiguration(TypedDict, closed=True):
    guardrail_identifier: (
        "capo_bedrock_runtime.types.guardrail_identifier.GuardrailIdentifier"
    )
    """<p>The identifier for the guardrail.</p>"""
    guardrail_version: "capo_bedrock_runtime.types.guardrail_version.GuardrailVersion"
    """<p>The version of the guardrail.</p>"""
    trace: "capo_bedrock_runtime.types.guardrail_trace.GuardrailTrace"
    """<p>The trace behavior for the guardrail.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailConfiguration) -> dict:
    out: dict = {}
    out["guardrailIdentifier"] = value.get("guardrail_identifier", "")
    out["guardrailVersion"] = value.get("guardrail_version", "")
    import capo_bedrock_runtime.types.guardrail_trace

    out["trace"] = capo_bedrock_runtime.types.guardrail_trace._serialize_json(
        value.get("trace", "disabled")
    )
    return out
