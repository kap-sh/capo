"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ComponentTypeSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.component_type_summary

ComponentTypeSummaries: TypeAlias = list[
    "capo_iottwinmaker.types.component_type_summary.ComponentTypeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComponentTypeSummaries:
    import capo_iottwinmaker.types.component_type_summary

    out: ComponentTypeSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iottwinmaker.types.component_type_summary._deserialize_json(item)
        )
    return out
