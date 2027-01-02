"""Generated from Smithy shape ``com.amazonaws.sagemakera2iruntime#HumanLoopSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_a2i_runtime.types.human_loop_summary

HumanLoopSummaries: TypeAlias = list[
    "capo_sagemaker_a2i_runtime.types.human_loop_summary.HumanLoopSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HumanLoopSummaries:
    import capo_sagemaker_a2i_runtime.types.human_loop_summary

    out: HumanLoopSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker_a2i_runtime.types.human_loop_summary._deserialize_json(item)
        )
    return out
