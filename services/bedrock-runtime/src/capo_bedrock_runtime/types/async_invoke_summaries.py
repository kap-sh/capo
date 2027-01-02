"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#AsyncInvokeSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.async_invoke_summary

AsyncInvokeSummaries: TypeAlias = list[
    "capo_bedrock_runtime.types.async_invoke_summary.AsyncInvokeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AsyncInvokeSummaries:
    import capo_bedrock_runtime.types.async_invoke_summary

    out: AsyncInvokeSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_runtime.types.async_invoke_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: AsyncInvokeSummaries) -> list[Any]:
    import capo_bedrock_runtime.types.async_invoke_summary

    return [
        capo_bedrock_runtime.types.async_invoke_summary._redact_sensitive(item)
        for item in value
    ]
