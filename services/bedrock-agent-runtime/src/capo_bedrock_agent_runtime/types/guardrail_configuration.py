"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailConfiguration``."""

from typing_extensions import TypedDict


class GuardrailConfiguration(TypedDict, closed=True):
    guardrail_id: "str"
    """<p>The unique identifier for the guardrail.</p>"""
    guardrail_version: "str"
    """<p>The version of the guardrail.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailConfiguration) -> dict:
    out: dict = {}
    out["guardrailId"] = value["guardrail_id"]
    out["guardrailVersion"] = value["guardrail_version"]
    return out
