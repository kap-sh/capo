"""Generated from Smithy shape ``com.amazonaws.iot#BehaviorModelTrainingSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.behavior_model_training_summary

BehaviorModelTrainingSummaries: TypeAlias = list[
    "capo_iot.types.behavior_model_training_summary.BehaviorModelTrainingSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BehaviorModelTrainingSummaries:
    import capo_iot.types.behavior_model_training_summary

    out: BehaviorModelTrainingSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.behavior_model_training_summary._deserialize_json(item)
        )
    return out
