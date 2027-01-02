"""Generated from Smithy shape ``com.amazonaws.osis#PipelineSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.pipeline_summary

PipelineSummaryList: TypeAlias = list[
    "capo_osis.types.pipeline_summary.PipelineSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PipelineSummaryList:
    import capo_osis.types.pipeline_summary

    out: PipelineSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.pipeline_summary._deserialize_json(item))
    return out
