"""Generated from Smithy shape ``com.amazonaws.wellarchitected#TemplateShareSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.template_share_summary

TemplateShareSummaries: TypeAlias = list[
    "capo_wellarchitected.types.template_share_summary.TemplateShareSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TemplateShareSummaries:
    import capo_wellarchitected.types.template_share_summary

    out: TemplateShareSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.template_share_summary._deserialize_json(item)
        )
    return out
