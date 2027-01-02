"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ComputationModelExecutionSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.computation_model_execution_summary_key
    import capo_iotsitewise.types.computation_model_execution_summary_value

ComputationModelExecutionSummary: TypeAlias = dict[
    "capo_iotsitewise.types.computation_model_execution_summary_key.ComputationModelExecutionSummaryKey",
    "capo_iotsitewise.types.computation_model_execution_summary_value.ComputationModelExecutionSummaryValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComputationModelExecutionSummary:
    out: ComputationModelExecutionSummary = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
