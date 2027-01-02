"""Generated from Smithy shape ``com.amazonaws.iot#JobTemplateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.job_template_summary

JobTemplateSummaryList: TypeAlias = list[
    "capo_iot.types.job_template_summary.JobTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobTemplateSummaryList:
    import capo_iot.types.job_template_summary

    out: JobTemplateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.job_template_summary._deserialize_json(item))
    return out
