"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ComputationModelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.computation_model_summary

ComputationModelSummaries: TypeAlias = list[
    "capo_iotsitewise.types.computation_model_summary.ComputationModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComputationModelSummaries:
    import capo_iotsitewise.types.computation_model_summary

    out: ComputationModelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.computation_model_summary._deserialize_json(item)
        )
    return out
