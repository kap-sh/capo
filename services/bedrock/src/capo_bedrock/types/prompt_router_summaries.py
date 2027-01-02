"""Generated from Smithy shape ``com.amazonaws.bedrock#PromptRouterSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.prompt_router_summary

PromptRouterSummaries: TypeAlias = list[
    "capo_bedrock.types.prompt_router_summary.PromptRouterSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PromptRouterSummaries:
    import capo_bedrock.types.prompt_router_summary

    out: PromptRouterSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.prompt_router_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: PromptRouterSummaries) -> list[Any]:
    import capo_bedrock.types.prompt_router_summary

    return [
        capo_bedrock.types.prompt_router_summary._redact_sensitive(item)
        for item in value
    ]
