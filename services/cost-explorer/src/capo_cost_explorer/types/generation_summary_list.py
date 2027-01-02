"""Generated from Smithy shape ``com.amazonaws.costexplorer#GenerationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.generation_summary

GenerationSummaryList: TypeAlias = list[
    "capo_cost_explorer.types.generation_summary.GenerationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GenerationSummaryList:
    import capo_cost_explorer.types.generation_summary

    out: GenerationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.generation_summary._deserialize_aws_json_1_1(item)
        )
    return out
