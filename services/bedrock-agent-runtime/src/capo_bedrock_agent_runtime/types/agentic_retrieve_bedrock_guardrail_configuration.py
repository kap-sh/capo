"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveBedrockGuardrailConfiguration``."""

from typing_extensions import TypedDict


class AgenticRetrieveBedrockGuardrailConfiguration(TypedDict, closed=True):
    guardrail_id: "str"
    """<p>The unique identifier of the guardrail.</p>"""
    guardrail_version: "str"
    """<p>The version of the guardrail to use.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgenticRetrieveBedrockGuardrailConfiguration) -> dict:
    out: dict = {}
    out["guardrailId"] = value["guardrail_id"]
    out["guardrailVersion"] = value["guardrail_version"]
    return out
