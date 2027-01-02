"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ContextSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.context_summary

ContextSummaries: TypeAlias = list[
    "capo_wellarchitected.types.context_summary.ContextSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContextSummaries:
    import capo_wellarchitected.types.context_summary

    out: ContextSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.context_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: ContextSummaries) -> list[Any]:
    import capo_wellarchitected.types.context_summary

    return [
        capo_wellarchitected.types.context_summary._redact_sensitive(item)
        for item in value
    ]
