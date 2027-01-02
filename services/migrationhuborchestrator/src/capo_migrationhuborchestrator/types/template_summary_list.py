"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#TemplateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.template_summary

TemplateSummaryList: TypeAlias = list[
    "capo_migrationhuborchestrator.types.template_summary.TemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TemplateSummaryList:
    import capo_migrationhuborchestrator.types.template_summary

    out: TemplateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhuborchestrator.types.template_summary._deserialize_json(item)
        )
    return out
