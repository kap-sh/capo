"""Generated from Smithy shape ``com.amazonaws.quicksight#TemplateVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.template_version_summary

TemplateVersionSummaryList: TypeAlias = list[
    "capo_quicksight.types.template_version_summary.TemplateVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TemplateVersionSummaryList:
    import capo_quicksight.types.template_version_summary

    out: TemplateVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.template_version_summary._deserialize_json(item)
        )
    return out
