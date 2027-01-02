"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#TemplateStepGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.template_step_group_summary

TemplateStepGroupSummaryList: TypeAlias = list[
    "capo_migrationhuborchestrator.types.template_step_group_summary.TemplateStepGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TemplateStepGroupSummaryList:
    import capo_migrationhuborchestrator.types.template_step_group_summary

    out: TemplateStepGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhuborchestrator.types.template_step_group_summary._deserialize_json(
                item
            )
        )
    return out
