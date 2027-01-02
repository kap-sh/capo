"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailStatusReasons``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_status_reason

GuardrailStatusReasons: TypeAlias = list[
    "capo_bedrock.types.guardrail_status_reason.GuardrailStatusReason"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailStatusReasons:
    return [item for item in data if item is not None]


def _redact_sensitive(value: GuardrailStatusReasons) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
