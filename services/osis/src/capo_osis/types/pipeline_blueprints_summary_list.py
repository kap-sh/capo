"""Generated from Smithy shape ``com.amazonaws.osis#PipelineBlueprintsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.pipeline_blueprint_summary

PipelineBlueprintsSummaryList: TypeAlias = list[
    "capo_osis.types.pipeline_blueprint_summary.PipelineBlueprintSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PipelineBlueprintsSummaryList:
    import capo_osis.types.pipeline_blueprint_summary

    out: PipelineBlueprintsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.pipeline_blueprint_summary.deserialize_json(item))
    return out
