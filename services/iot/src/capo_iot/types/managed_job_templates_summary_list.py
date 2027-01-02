"""Generated from Smithy shape ``com.amazonaws.iot#ManagedJobTemplatesSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.managed_job_template_summary

ManagedJobTemplatesSummaryList: TypeAlias = list[
    "capo_iot.types.managed_job_template_summary.ManagedJobTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedJobTemplatesSummaryList:
    import capo_iot.types.managed_job_template_summary

    out: ManagedJobTemplatesSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.managed_job_template_summary._deserialize_json(item))
    return out
