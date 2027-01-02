"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ComponentSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.component_summary

ComponentSummaries: TypeAlias = list[
    "capo_iottwinmaker.types.component_summary.ComponentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComponentSummaries:
    import capo_iottwinmaker.types.component_summary

    out: ComponentSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.component_summary._deserialize_json(item))
    return out
