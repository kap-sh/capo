"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ComputationModelDataBindingUsageSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.computation_model_data_binding_usage_summary

ComputationModelDataBindingUsageSummaries: TypeAlias = list[
    "capo_iotsitewise.types.computation_model_data_binding_usage_summary.ComputationModelDataBindingUsageSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComputationModelDataBindingUsageSummaries:
    import capo_iotsitewise.types.computation_model_data_binding_usage_summary

    out: ComputationModelDataBindingUsageSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.computation_model_data_binding_usage_summary._deserialize_json(
                item
            )
        )
    return out
