"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailContentFilters``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_content_filter

GuardrailContentFilters: TypeAlias = list[
    "capo_bedrock.types.guardrail_content_filter.GuardrailContentFilter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailContentFilters:
    import capo_bedrock.types.guardrail_content_filter

    out: GuardrailContentFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.guardrail_content_filter._deserialize_json(item))
    return out


def _redact_sensitive(value: GuardrailContentFilters) -> list[Any]:
    import capo_bedrock.types.guardrail_content_filter

    return [
        capo_bedrock.types.guardrail_content_filter._redact_sensitive(item)
        for item in value
    ]
